using System.Net.Http.Json;
using System.Text.Json;
using Npgsql;
using PriceHorizon.Predict;

namespace PriceHorizon.Query;

// @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
// @app-spec specs/application/technical/model-registry.md § Model registry
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
internal sealed class ExternalModels(NpgsqlDataSource database, IConfiguration configuration, IHttpClientFactory clients)
{
    internal sealed record Destination(string Provider, string Version);
    internal sealed record Reply(string Model, string Content);

    private Uri? Endpoint(string provider)
    {
        if (!bool.TryParse(configuration["ROUTING_AIR_GAPPED"], out var isolated) || isolated) return null;
        try
        {
            using var mappings = JsonDocument.Parse(configuration["ROUTING_PROVIDERS"] ?? "{}");
            if (mappings.RootElement.ValueKind != JsonValueKind.Object) return null;
            var matches = mappings.RootElement.EnumerateObject().Where(p => p.NameEquals(provider)).ToArray();
            if (matches.Length != 1 || matches[0].Value.ValueKind != JsonValueKind.String ||
                !Uri.TryCreate(matches[0].Value.GetString(), UriKind.Absolute, out var uri) ||
                uri.Scheme != Uri.UriSchemeHttps || uri.UserInfo.Length != 0 ||
                uri.PathAndQuery != "/" || uri.Fragment.Length != 0) return null;
            return new Uri(uri, "/api/chat");
        }
        catch (JsonException)
        {
            return null;
        }
    }

    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    // A destination supplied for a fallback must independently match the current choice.
    public async Task<Reply?> AttemptAsync(LanguageCall call, Func<CancellationToken, Task> authorize,
        CancellationToken ct, Destination? requested = null)
    {
        if (!bool.TryParse(configuration["ROUTING_AIR_GAPPED"], out var isolated) || isolated) return null;
        try
        {
            await using var db = await database.OpenConnectionAsync(ct);
            await using var tx = await db.BeginTransactionAsync(ct);
            // The read gets a fresh snapshot after acquiring the gate. Customer changes
            // serialize against dispatch, including when a previous attempt timed out.
            await using var gate = new NpgsqlCommand("SELECT pg_advisory_xact_lock_shared(18480,13)", db, tx);
            await gate.ExecuteNonQueryAsync(ct);
            await using var current = new NpgsqlCommand("""
                SELECT r->>'provider', r->>'version'
                FROM control_plane.confirmed_routes, jsonb_array_elements(routes) r
                WHERE r->>'kind'=$1
                """, db, tx);
            current.Parameters.AddWithValue(call.Kind);
            Destination actual;
            await using (var row = await current.ExecuteReaderAsync(ct))
            {
                if (!await row.ReadAsync(ct)) return null;
                actual = new(row.GetString(0), row.GetString(1));
                if (await row.ReadAsync(ct) || requested != null && actual != requested) return null;
            }
            var endpoint = Endpoint(actual.Provider);
            if (endpoint is null) return null;
            using var client = clients.CreateClient("external-model");
            using var request = new HttpRequestMessage(HttpMethod.Post, endpoint)
            {
                Content = JsonContent.Create(new { kind = call.Kind, model = actual.Version, input = call.Input })
            };
            request.Headers.ConnectionClose = true;
            await authorize(ct);
            using var response = await client.SendAsync(request, ct);
            response.EnsureSuccessStatusCode();
            var reply = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
            if (reply.GetProperty("model").GetString() != actual.Version)
                throw new JsonException("Provider returned an unexpected model version.");
            return new Reply($"{actual.Provider}@{actual.Version}",
                reply.GetProperty("message").GetProperty("content").GetString() ?? throw new JsonException());
        }
        catch (NpgsqlException) when (!ct.IsCancellationRequested)
        {
            // No verified permission. Only the local path is available.
            return null;
        }
    }
}
