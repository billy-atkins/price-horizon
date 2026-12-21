using System.Data.Common;
using System.Net.Http.Json;
using System.Text.Json;

namespace PriceHorizon.Predict;

// @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
// @app-spec specs/application/technical/model-registry.md § Model registry
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
public sealed class ProviderDispatch(DbDataSource database, Func<string,string?> configuration, Func<HttpClient> createClient)
{
    public sealed record Destination(string Provider, string Version);
    public sealed record Reply(string Model, string Content);

    private Uri? Endpoint(string provider)
    {
        if (!bool.TryParse(configuration("ROUTING_AIR_GAPPED"), out var isolated) || isolated) return null;
        try
        {
            using var mappings = JsonDocument.Parse(configuration("ROUTING_PROVIDERS") ?? "{}");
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

    // @app-spec specs/application/product/platform-and-compliance-operations/deployment-topology.md § Deployment Topology § Frontier Models
    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    public async Task<Reply?> AttemptAsync(LanguageCall call, Func<CancellationToken, Task> authorize,
        CancellationToken ct, Destination? requested = null)
    {
        // A destination supplied for a fallback must independently match the current choice.
        if (!bool.TryParse(configuration("ROUTING_AIR_GAPPED"), out var isolated) || isolated) return null;
        try
        {
            await using var db = await database.OpenConnectionAsync(ct);
            await using var tx = await db.BeginTransactionAsync(ct);
            // The read gets a fresh snapshot after acquiring the gate. Customer changes
            // serialize against dispatch, including when a previous attempt timed out.
            await using var gate = db.CreateCommand();
            gate.Transaction = tx;
            gate.CommandText = "SELECT pg_advisory_xact_lock_shared(18480,13)";
            await gate.ExecuteNonQueryAsync(ct);
            await using var current = db.CreateCommand();
            current.Transaction = tx;
            current.CommandText = """
                SELECT r->>'provider', r->>'version'
                FROM control_plane.confirmed_routes, jsonb_array_elements(routes) r
                WHERE r->>'kind'=$1
                """;
            var kind = current.CreateParameter();
            kind.Value = call.Kind;
            current.Parameters.Add(kind);
            Destination actual;
            await using (var row = await current.ExecuteReaderAsync(ct))
            {
                if (!await row.ReadAsync(ct)) return null;
                actual = new(row.GetString(0), row.GetString(1));
                if (await row.ReadAsync(ct) || requested != null && actual != requested) return null;
            }
            var endpoint = Endpoint(actual.Provider);
            if (endpoint is null) return null;
            using var client = createClient();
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
        catch (DbException) when (!ct.IsCancellationRequested)
        {
            // No verified permission. Only the local path is available.
            return null;
        }
    }
}
