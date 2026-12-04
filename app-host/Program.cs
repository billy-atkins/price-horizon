// @app-spec specs/application/technical/environments.md § Environments § Local
using Aspire.Hosting.ApplicationModel;
using Microsoft.Extensions.Configuration;

var builder = DistributedApplication.CreateBuilder(args);
var clientSecret = builder.AddParameter("workload-secret", secret: true);
var workerSecret = LocalSecret("materialization-secret");
var dbPassword = LocalSecret("publication-db-password");
var readerPassword = LocalSecret("query-db-password");
var queryPersonPassword = LocalSecret("query-person-password");
var queryTestClientSecret = LocalSecret("query-test-client-secret");
var identityPort = builder.Configuration.GetValue("LocalPorts:Identity", 18480);
var modelPort = builder.Configuration.GetValue("LocalPorts:Model", 18481);
var identityOrigin = $"http://localhost:{identityPort}";
var issuer = $"{identityOrigin}/realms/pricehorizon";

var identity = builder.AddContainer("identity", "quay.io/keycloak/keycloak", "26.8.2")
    .WithBindMount("realm", "/opt/keycloak/data/import", isReadOnly: true)
    .WithArgs("start-dev", "--import-realm")
    .WithEnvironment("MODEL_CALLER_SECRET", clientSecret)
    .WithEnvironment("MATERIALIZATION_SECRET", workerSecret)
    .WithEnvironment("LOCAL_QUERY_PERSON_PASSWORD", queryPersonPassword)
    .WithEnvironment("LOCAL_QUERY_TEST_CLIENT_SECRET", queryTestClientSecret)
    .WithEnvironment("KC_HOSTNAME", identityOrigin)
    .WithHttpEndpoint(port: identityPort, targetPort: 8080, name: "http")
    .WithHttpHealthCheck("/realms/pricehorizon/.well-known/openid-configuration");

var model = builder.AddContainer("model-service", "pricehorizon/model-service", "latest")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("MODEL_ISSUER", issuer)
    .WithEnvironment("MODEL_LOCAL_IDENTITY_ORIGIN", identity.GetEndpoint("http"))
    .WithEnvironment("MODEL_JWKS_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/certs"))
    .WithHttpEndpoint(port: modelPort, targetPort: 8080, name: "http")
    .WithHttpHealthCheck("/ready")
    .WaitFor(identity);

var database = builder.AddContainer("publication-db", "postgres", "19.0")
    .WithEnvironment("POSTGRES_USER", "materialization")
    .WithEnvironment("POSTGRES_PASSWORD", dbPassword)
    .WithEnvironment("POSTGRES_DB", "pricehorizon")
    .WithEnvironment("QUERY_DB_PASSWORD", readerPassword)
    .WithBindMount("postgres/query-reader.sql", "/docker-entrypoint-initdb.d/01-query-reader.sql", isReadOnly: true)
    .WithEndpoint(targetPort: 5432, name: "tcp")
    .WithContainerRuntimeArgs("--health-cmd", "pg_isready -U materialization -d pricehorizon",
        "--health-interval", "2s", "--health-start-period", "5s");
var temporal = builder.AddContainer("temporal", "temporalio/temporal", "1.10.1")
    .WithArgs("server", "start-dev", "--ip", "0.0.0.0", "--headless")
    .WithEndpoint(targetPort: 7233, name: "grpc")
    .WithContainerRuntimeArgs("--health-cmd", "temporal operator cluster health --address localhost:7233",
        "--health-interval", "2s", "--health-start-period", "5s");
var dbEndpoint = database.GetEndpoint("tcp");
var grpc = temporal.GetEndpoint("grpc");
builder.AddContainer("materialization", "pricehorizon/materialization", "latest")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("DB_HOST", dbEndpoint.Property(EndpointProperty.Host))
    .WithEnvironment("DB_PORT", dbEndpoint.Property(EndpointProperty.Port))
    .WithEnvironment("DB_PASSWORD", dbPassword)
    .WithEnvironment("MATERIALIZATION_SECRET", workerSecret)
    .WithEnvironment("TOKEN_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/token"))
    .WithEnvironment("INFERENCE_URL", ReferenceExpression.Create($"{model.GetEndpoint("http")}/inferences"))
    .WithEnvironment("LOCAL_IDENTITY_ORIGIN", identity.GetEndpoint("http"))
    .WithEnvironment("LOCAL_MODEL_ORIGIN", model.GetEndpoint("http"))
    .WithEnvironment("TEMPORAL_ADDRESS", ReferenceExpression.Create(
        $"{grpc.Property(EndpointProperty.Host)}:{grpc.Property(EndpointProperty.Port)}"))
    .WaitFor(database).WaitFor(temporal).WaitFor(model);

builder.AddContainer("query-service", "pricehorizon/query", "latest")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("DB_HOST", dbEndpoint.Property(EndpointProperty.Host))
    .WithEnvironment("DB_PORT", dbEndpoint.Property(EndpointProperty.Port))
    .WithEnvironment("DB_PASSWORD", readerPassword)
    .WithEnvironment("TEMPORAL_ADDRESS", ReferenceExpression.Create(
        $"{grpc.Property(EndpointProperty.Host)}:{grpc.Property(EndpointProperty.Port)}"))
    .WaitFor(database).WaitFor(temporal);

builder.Build().Run();

IResourceBuilder<ParameterResource> LocalSecret(string name)
{
    var value = builder.Configuration[$"Parameters:{name}"] ??
        Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(32));
    return builder.AddParameter(name, () => value, secret: true);
}

public sealed class ForecastAppHost { }
