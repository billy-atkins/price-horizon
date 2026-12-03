// @app-spec specs/application/technical/environments.md § Environments § Local
using Aspire.Hosting.ApplicationModel;
using Microsoft.Extensions.Configuration;

var builder = DistributedApplication.CreateBuilder(args);
var clientSecret = builder.AddParameter("workload-secret", secret: true);
var identityPort = builder.Configuration.GetValue("LocalPorts:Identity", 18480);
var modelPort = builder.Configuration.GetValue("LocalPorts:Model", 18481);
var identityOrigin = $"http://localhost:{identityPort}";
var issuer = $"{identityOrigin}/realms/pricehorizon";

var identity = builder.AddContainer("identity", "quay.io/keycloak/keycloak", "26.8.2")
    .WithBindMount("realm", "/opt/keycloak/data/import", isReadOnly: true)
    .WithArgs("start-dev", "--import-realm")
    .WithEnvironment("MODEL_CALLER_SECRET", clientSecret)
    .WithEnvironment("KC_HOSTNAME", identityOrigin)
    .WithHttpEndpoint(port: identityPort, targetPort: 8080, name: "http")
    .WithHttpHealthCheck("/realms/pricehorizon/.well-known/openid-configuration");

builder.AddContainer("model-service", "pricehorizon/model-service", "latest")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("MODEL_ISSUER", issuer)
    .WithEnvironment("MODEL_LOCAL_IDENTITY_ORIGIN", identity.GetEndpoint("http"))
    .WithEnvironment("MODEL_JWKS_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/certs"))
    .WithHttpEndpoint(port: modelPort, targetPort: 8080, name: "http")
    .WithHttpHealthCheck("/ready")
    .WaitFor(identity);

builder.Build().Run();

public sealed class ForecastAppHost { }
