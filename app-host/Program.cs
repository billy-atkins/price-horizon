// @app-spec specs/application/technical/environments.md § Environments § Local
using Aspire.Hosting.ApplicationModel;
using Microsoft.Extensions.Configuration;

var builder = DistributedApplication.CreateBuilder(args);
var clientSecret = builder.AddParameter("workload-secret", secret: true);
var workerSecret = LocalSecret("materialization-secret");
var queryInferenceSecret = LocalSecret("query-inference-secret");
var dbPassword = LocalSecret("publication-db-password");
var bootstrapPassword = LocalSecret("bootstrap-db-password");
var readerPassword = LocalSecret("query-db-password");
var demoVectorPassword = LocalSecret("demo-vector-password");
var otherVectorPassword = LocalSecret("other-vector-password");
var intakePassword = LocalSecret("intake-db-password");
var queryPersonPassword = LocalSecret("query-person-password");
var queryTestClientSecret = LocalSecret("query-test-client-secret");
var adminPassword = LocalSecret("control-admin-password");
var adminClientSecret = LocalSecret("control-client-secret");
var controlDbPassword = LocalSecret("control-db-password");
var controlWorkloadSecret = LocalSecret("control-workload-secret");
var identityPort = builder.Configuration.GetValue("LocalPorts:Identity", 18480);
var modelPort = builder.Configuration.GetValue("LocalPorts:Model", 18481);
var identityOrigin = $"http://localhost:{identityPort}";
var webPort = builder.Configuration.GetValue("LocalPorts:Web", modelPort + 1);
var webOrigin = $"http://localhost:{webPort}";
var queryPort = builder.Configuration.GetValue("LocalPorts:Query", modelPort + 2);
var queryOrigin = $"http://localhost:{queryPort}";
var issuer = $"{identityOrigin}/realms/pricehorizon";

var identity = builder.AddContainer("identity", "quay.io/keycloak/keycloak", "26.8.2")
    .WithBindMount("realm", "/opt/keycloak/data/import", isReadOnly: true)
    .WithArgs("start-dev", "--import-realm")
    .WithEnvironment("MODEL_CALLER_SECRET", clientSecret)
    .WithEnvironment("MATERIALIZATION_SECRET", workerSecret)
    .WithEnvironment("QUERY_INFERENCE_SECRET", queryInferenceSecret)
    .WithEnvironment("LOCAL_QUERY_PERSON_PASSWORD", queryPersonPassword)
    .WithEnvironment("LOCAL_QUERY_TEST_CLIENT_SECRET", queryTestClientSecret)
    .WithEnvironment("LOCAL_CONTROL_ADMIN_PASSWORD", adminPassword)
    .WithEnvironment("LOCAL_CONTROL_CLIENT_SECRET", adminClientSecret)
    .WithEnvironment("LOCAL_CONTROL_WORKLOAD_SECRET", controlWorkloadSecret)
    .WithEnvironment("KC_HOSTNAME", identityOrigin)
    .WithEnvironment("LOCAL_WEB_ORIGIN", webOrigin)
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

var database = builder.AddContainer("publication-db", "pgvector/pgvector", "0.8.7-pg19")
    .WithEnvironment("POSTGRES_USER", "postgres")
    .WithEnvironment("POSTGRES_PASSWORD", bootstrapPassword)
    .WithEnvironment("MATERIALIZATION_DB_PASSWORD", dbPassword)
    .WithEnvironment("POSTGRES_DB", "pricehorizon")
    .WithEnvironment("DEMO_VECTOR_PASSWORD", demoVectorPassword)
    .WithEnvironment("OTHER_VECTOR_PASSWORD", otherVectorPassword)
    .WithEnvironment("QUERY_DB_PASSWORD", readerPassword)
    .WithEnvironment("INTAKE_DB_PASSWORD", intakePassword)
    .WithEnvironment("CONTROL_DB_PASSWORD", controlDbPassword)
    .WithBindMount("postgres/publication-writer.sql", "/docker-entrypoint-initdb.d/00-publication-writer.sql", isReadOnly: true)
    .WithBindMount("../backend/control-plane-service/claim-mapping.sql", "/docker-entrypoint-initdb.d/02-claim-mapping.sql", isReadOnly: true)
    .WithBindMount("postgres/control-plane-local.sql", "/docker-entrypoint-initdb.d/03-control-plane.sql", isReadOnly: true)
    .WithBindMount("postgres/query-reader.sql", "/docker-entrypoint-initdb.d/01-query-reader.sql", isReadOnly: true)
    .WithBindMount("../backend/query-service/intake.sql", "/docker-entrypoint-initdb.d/04-intake.sql", isReadOnly: true)
    .WithBindMount("postgres/query-intake-local.sql", "/docker-entrypoint-initdb.d/05-intake-local.sql", isReadOnly: true)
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

var interpreter = builder.AddContainer("question-interpreter", "ollama/ollama", "0.40.18")
    .WithVolume("pricehorizon-intake-models", "/root/.ollama")
    .WithHttpEndpoint(targetPort: 11434, name: "http");
var query = builder.AddContainer("query-service", "pricehorizon/query", "latest")
    .WithEnvironment("ASPNETCORE_ENVIRONMENT", "Development")
    .WithEnvironment("QUERY_ISSUER", issuer)
    .WithEnvironment("QUERY_AUDIENCE", "pricehorizon-query-service")
    .WithEnvironment("QUERY_PERSON_CLIENT", "pricehorizon-web")
    .WithEnvironment("QUERY_INFERENCE_SECRET", queryInferenceSecret)
    .WithEnvironment("TOKEN_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/token"))
    .WithEnvironment("INFERENCE_URL", ReferenceExpression.Create($"{model.GetEndpoint("http")}/inferences"))
    .WithEnvironment("LOCAL_MODEL_ORIGIN", model.GetEndpoint("http"))
    .WithEnvironment("QUERY_APPLICATION_VERSION", "local-query-1")
    .WithEnvironment("INTAKE_DB_PASSWORD", intakePassword)
    .WithEnvironment("LOCAL_IDENTITY_ORIGIN", identity.GetEndpoint("http"))
    .WithEnvironment("QUERY_JWKS_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/certs"))
    .WithEnvironment("WEB_ORIGIN", webOrigin)
    .WithEnvironment("VectorPasswords__demo-unit", demoVectorPassword)
    .WithEnvironment("VectorPasswords__other-unit", otherVectorPassword)
    .WithEnvironment("LOCAL_EMBEDDING_ORIGIN", interpreter.GetEndpoint("http"))
    .WithEnvironment("INTERPRETER_URL", interpreter.GetEndpoint("http"))
    .WithEnvironment("INTERPRETER_MODEL", builder.Configuration["Intake:Model"] ?? "qwen2.5:0.5b")
    .WithHttpEndpoint(port: queryPort, targetPort: 8080, name: "http")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("DB_HOST", dbEndpoint.Property(EndpointProperty.Host))
    .WithEnvironment("DB_PORT", dbEndpoint.Property(EndpointProperty.Port))
    .WithEnvironment("DB_PASSWORD", readerPassword)
    .WithHttpHealthCheck("/ready")
    .WithEnvironment("TEMPORAL_ADDRESS", ReferenceExpression.Create(
        $"{grpc.Property(EndpointProperty.Host)}:{grpc.Property(EndpointProperty.Port)}"))
    .WaitFor(database).WaitFor(temporal);

builder.AddContainer("control-plane-service", "pricehorizon/control-plane", "latest")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("ASPNETCORE_ENVIRONMENT", "Development")
    .WithEnvironment("CONTROL_ISSUER", issuer)
    .WithEnvironment("CONTROL_AUDIENCE", "pricehorizon-control-plane")
    .WithEnvironment("CONTROL_PERSON_CLIENT", "local-control-person")
    .WithEnvironment("CONTROL_GROUP_CLAIM", "groups")
    .WithEnvironment("LOCAL_IDENTITY_ORIGIN", identity.GetEndpoint("http"))
    .WithEnvironment("CONTROL_JWKS_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/certs"))
    .WithEnvironment("DB_HOST", dbEndpoint.Property(EndpointProperty.Host))
    .WithEnvironment("DB_PORT", dbEndpoint.Property(EndpointProperty.Port))
    .WithEnvironment("DB_USER", "control_plane_reader")
    .WithEnvironment("DB_PASSWORD", controlDbPassword)
    .WithEnvironment("TEMPORAL_ADDRESS", ReferenceExpression.Create(
        $"{grpc.Property(EndpointProperty.Host)}:{grpc.Property(EndpointProperty.Port)}"))
    .WithHttpEndpoint(targetPort: 8080, name: "http")
    .WithHttpHealthCheck("/ready")
    .WaitFor(identity).WaitFor(database).WaitFor(temporal);

builder.AddContainer("web", "pricehorizon/web", "latest")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("QUERY_ORIGIN", queryOrigin)
    .WithEnvironment("OIDC_AUTHORITY", issuer)
    .WithHttpEndpoint(port: webPort, targetPort: 8080, name: "http")
    .WaitFor(query).WaitFor(identity);

builder.Build().Run();

IResourceBuilder<ParameterResource> LocalSecret(string name)
{
    var value = builder.Configuration[$"Parameters:{name}"] ??
        Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(32));
    return builder.AddParameter(name, () => value, secret: true);
}

public sealed class ForecastAppHost { }
