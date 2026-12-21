using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Text.Json;

namespace PriceHorizon.Predict;

// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
public sealed class ModelInferenceException(System.Net.HttpStatusCode status, string code, string requestId)
    : HttpRequestException($"Model Service returned {(int)status} ({code}); request ID {requestId}.", null, status)
{
    public string Code { get; } = code;
    public string RequestId { get; } = requestId;
}

// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
public sealed class ModelClient(HttpClient http, Uri tokenEndpoint, Uri inferenceEndpoint, string secret,
    Uri? localIdentityOrigin = null, Uri? localModelOrigin = null, string clientId = "materialization") : IModelInference
{
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    private static void RequireTransport(Uri endpoint, Uri? localOrigin, string resource)
    {
        if (endpoint.IsAbsoluteUri && endpoint.UserInfo.Length == 0 &&
            (endpoint.Scheme == Uri.UriSchemeHttps ||
            (endpoint.Scheme == Uri.UriSchemeHttp && localOrigin is not null &&
             endpoint.GetLeftPart(UriPartial.Authority) == localOrigin.GetLeftPart(UriPartial.Authority) &&
             (endpoint.IsLoopback || endpoint.Host == resource + ".dev.internal"))))
            return;
        throw new InvalidOperationException($"Untrusted {resource} endpoint.");
    }

    public async Task<(string Token, string Authority, string Subject)> Authenticate(CancellationToken ct)
    {
        RequireTransport(tokenEndpoint, localIdentityOrigin, "identity");
        using var fields = new FormUrlEncodedContent(new Dictionary<string, string>
        {
            ["grant_type"] = "client_credentials",
            ["client_id"] = clientId,
            ["client_secret"] = secret,
            ["scope"] = "inference.invoke"
        });
        using var response = await http.PostAsync(tokenEndpoint, fields, ct);
        response.EnsureSuccessStatusCode();
        var payload = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
        var token = payload.GetProperty("access_token").GetString()!;
        // The token comes directly from this worker's configured identity provider.
        var segment = token.Split('.')[1].Replace('-', '+').Replace('_', '/');
        using var claims = JsonDocument.Parse(Convert.FromBase64String(segment.PadRight((segment.Length + 3) / 4 * 4, '=')));
        return (token, claims.RootElement.GetProperty("iss").GetString()!,
            claims.RootElement.GetProperty("sub").GetString()!);
    }

    public Task<JsonElement> InvokeAsync(string model, string version, object inputs, CancellationToken ct) =>
        InvokeAuthorizedAsync(model, version, inputs, ct, null);

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    public async Task<JsonElement> InvokeAuthorizedAsync(string model, string version, object inputs, CancellationToken ct,
        Func<CancellationToken,Task>? authorize)
    {
        RequireTransport(inferenceEndpoint, localModelOrigin, "model-service");
        var identity = await Authenticate(ct);
        using var request = new HttpRequestMessage(HttpMethod.Post, inferenceEndpoint);
        request.Headers.Authorization = new AuthenticationHeaderValue("Bearer", identity.Token);
        request.Content = JsonContent.Create(new { model, version, inputs });
        if (authorize != null) await authorize(ct);
        using var response = await http.SendAsync(request, ct);
        if (!response.IsSuccessStatusCode)
            throw await ReadFailureAsync(response, ct);
        var json = await response.Content.ReadFromJsonAsync<JsonElement>(ct);
        if (json.GetProperty("model").GetString() != model || json.GetProperty("version").GetString() != version)
            throw new InvalidDataException("Model Service returned an unpinned result.");
        return json.GetProperty("outputs");
    }

    // @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    private static async Task<HttpRequestException> ReadFailureAsync(HttpResponseMessage response, CancellationToken ct)
    {
        if (string.Equals(response.Content.Headers.ContentType?.MediaType, "application/problem+json",
            StringComparison.OrdinalIgnoreCase))
        {
            try
            {
                var problem = await response.Content.ReadFromJsonAsync<InferenceProblem>(ct);
                if (problem is not null && !string.IsNullOrWhiteSpace(problem.Code) &&
                    !string.IsNullOrWhiteSpace(problem.RequestId))
                    return new ModelInferenceException(response.StatusCode, problem.Code, problem.RequestId);
            }
            catch (JsonException)
            {
                // A malformed problem still represents a failed HTTP request.
            }
        }
        return new HttpRequestException($"Model Service returned HTTP {(int)response.StatusCode} without a readable problem.",
            null, response.StatusCode);
    }

    private sealed record InferenceProblem(string? Code, string? RequestId);
}
