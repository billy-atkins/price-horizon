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

    private readonly ProviderDispatch dispatch = new(database, key => configuration[key],
        () => clients.CreateClient("external-model"));

    // @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
    // @app-spec specs/application/technical/model-registry.md § Model registry
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    // A destination supplied for a fallback must independently match the current choice.
    public async Task<Reply?> AttemptAsync(LanguageCall call, Func<CancellationToken, Task> authorize,
        CancellationToken ct, Destination? requested = null)
    {
        var result = await dispatch.AttemptAsync(call, authorize, ct, requested == null
            ? null : new(requested.Provider, requested.Version));
        return result == null ? null : new(result.Model, result.Content);
    }
}
