// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes
// @app-spec specs/application/technical/environments.md § Environments § Local
// @app-spec specs/application/technical/identity-and-access.md § Platform admin access
// @app-spec specs/application/technical/model-registry.md § Model registry
// @app-spec specs/application/technical/secrets-management.md § Secrets management
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
using Aspire.Hosting.ApplicationModel;
using Microsoft.Extensions.Configuration;

var builder = DistributedApplication.CreateBuilder(args);
// Embedded test hosts have disposable databases and independent credentials.
var installed = System.Reflection.Assembly.GetEntryAssembly() == typeof(ForecastAppHost).Assembly;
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
var identityAdminPassword = LocalSecret("identity-admin-password");
var adminPassword = LocalSecret("control-admin-password");
var adminClientSecret = LocalSecret("control-client-secret");
var controlDbPassword = LocalSecret("control-db-password");
var controlWorkloadSecret = LocalSecret("control-workload-secret");
var supportPassword = LocalSecret("support-password");
var queryVaultId = LocalSecret("query-vault-id");
var workerVaultId = LocalSecret("worker-vault-id");
var scanTrackAccounts = builder.AddParameter("scantrack-accounts",
    () => builder.Configuration["Parameters:scantrack-accounts"] ?? "{}", secret: true);
var controlVaultId = LocalSecret("control-vault-id");
var emergencyVaultId = LocalSecret("emergency-vault-id");
var emergencyPassword = LocalSecret("emergency-password");
var vault = builder.AddContainer("installation-vault", "openbao/openbao", "2.7.3")
    .WithEnvironment("BAO_ADDR", "http://127.0.0.1:8200")
    .WithContainerFiles("/tmp", async (_, ct) =>
    [
        new ContainerFile { Name = "ph-seed-QUERY_ID", Contents = (await queryVaultId.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-SCANTRACK", Contents = (await scanTrackAccounts.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-WORKER_ID", Contents = (await workerVaultId.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-CONTROL_ID", Contents = (await controlVaultId.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-EMERGENCY_ID", Contents = (await emergencyVaultId.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-EMERGENCY", Contents = (await emergencyPassword.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-CONTROL_DB", Contents = (await controlDbPassword.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-CONTROL_CLIENT", Contents = (await adminClientSecret.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-QUERY_DB", Contents = (await readerPassword.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-INTAKE_DB", Contents = (await intakePassword.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-WORKER_DB", Contents = (await dbPassword.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-QUERY_MODEL", Contents = (await queryInferenceSecret.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-WORKER_MODEL", Contents = (await workerSecret.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-DEMO_VECTOR", Contents = (await demoVectorPassword.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
        new ContainerFile { Name = "ph-seed-OTHER_VECTOR", Contents = (await otherVectorPassword.Resource.GetValueAsync(ct))!, Mode = UnixFileMode.UserRead },
    ], 100, 100)
    .WithEntrypoint("sh")
    .WithArgs("-ec", """
        seed() { cat "/tmp/ph-seed-$1"; }
        umask 077
        home=/openbao/file
        cat >/tmp/installation.hcl <<'HCL'
        audit "file" "retrievals" { options { file_path = "/openbao/file/retrievals" } }
        storage "raft" {
          path = "/openbao/file/data"
          node_id = "pricehorizon-local"
        }
        listener "tcp" { address = "0.0.0.0:8200" tls_disable = 1 }
        cluster_addr = "https://127.0.0.1:8201"
        api_addr = "http://127.0.0.1:8200"
        HCL
        mkdir -p "$home/data"
        bao server -config=/tmp/installation.hcl >/tmp/server.log 2>&1 &
        server=$!
        until bao status >/dev/null 2>&1 || test "$?" = 2; do kill -0 "$server"; sleep 1; done
        if ! test -s "$home/bootstrap"; then
          bao operator init -key-shares=1 -key-threshold=1 >"$home/bootstrap"
        fi
        export BAO_TOKEN=$(awk '/Initial Root Token:/ {print $NF}' "$home/bootstrap")
        awk '/Unseal Key 1:/ {printf "%s",$NF}' "$home/bootstrap" | bao write sys/unseal key=- >/dev/null
        until bao status >/dev/null 2>&1; do kill -0 "$server"; sleep 1; done
        bao secrets list | grep -q '^secret/' || bao secrets enable -path=secret -version=2 kv
        bao auth list | grep -q '^approle/' || bao auth enable approle
        grant() {
          bao delete "auth/approle/role/$1" >/dev/null
          {
          printf '%s\n' 'path "sys/audit" { capabilities = ["read", "sudo"] }' "path \"sys/policies/acl/$1\" { capabilities = [\"read\"] }" "path \"secret/data/$1/*\" { capabilities = [\"read\"] }"
          case "$1" in
            control) echo 'path "secret/data/connectors/*" { capabilities = ["create", "read", "update"] }';;
            materialization) echo 'path "secret/data/connectors/*" { capabilities = ["read"] }';;
          esac
          } | bao policy write "$1" -
          bao write "auth/approle/role/$1" token_policies="$1" token_no_default_policy=true token_ttl=1m token_num_uses=1
          bao write "auth/approle/role/$1/role-id" role_id="$1"
          printf %s "$2" | bao write "auth/approle/role/$1/custom-secret-id" secret_id=- >/dev/null
        }
        save() { printf %s "$2" | bao kv put "secret/$1" value=- >/dev/null; }
        save query/database "$(seed QUERY_DB)"
        save query/intake "$(seed INTAKE_DB)"
        save query/inference "$(seed QUERY_MODEL)"
        save query/vector-demo-unit "$(seed DEMO_VECTOR)"
        save query/vector-other-unit "$(seed OTHER_VECTOR)"
        save materialization/database "$(seed WORKER_DB)"
        save materialization/scantrack "$(seed SCANTRACK)"
        save control/scantrack "$(seed SCANTRACK)"
        save materialization/inference "$(seed WORKER_MODEL)"
        save control/database "$(seed CONTROL_DB)"
        save control/identity "$(seed CONTROL_CLIENT)"
        save emergency/local-support "$(seed EMERGENCY)"
        test -s "$home/retrievals"
        grant emergency "$(seed EMERGENCY_ID)"
        grant control "$(seed CONTROL_ID)"
        grant materialization "$(seed WORKER_ID)"
        grant query "$(seed QUERY_ID)"
        unset BAO_TOKEN
        rm -f /tmp/ph-seed-*
        wait "$server"
        """.Replace("\r", ""))
    .WithHttpEndpoint(targetPort: 8200, name: "http")
    .WithHttpHealthCheck("/v1/sys/health");

if (installed)
    vault.WithVolume("pricehorizon-local-vault", "/openbao/file");

IResourceBuilder<ContainerResource> WithVault(IResourceBuilder<ContainerResource> service, IResourceBuilder<ParameterResource> id) =>
    service.WithEnvironment("VAULT_PROVIDER", "OpenBao")
        .WithEnvironment("VAULT_LOCAL_ASPIRE", "Development")
        .WithEnvironment("VAULT_ADDRESS", vault.GetEndpoint("http"))
        .WithEnvironment("VAULT_LOCAL_ORIGIN", vault.GetEndpoint("http"))
        .WithEnvironment("VAULT_SECRET_ID", id)
        .WaitFor(vault);

var identityPort = builder.Configuration.GetValue("LocalPorts:Identity", 18480);
var interpreterModel = builder.Configuration["Intake:Model"] ?? "qwen2.5:0.5b";
var modelPort = builder.Configuration.GetValue("LocalPorts:Model", 18481);
var identityOrigin = $"http://localhost:{identityPort}";
var webPort = builder.Configuration.GetValue("LocalPorts:Web", modelPort + 1);
var webOrigin = $"http://localhost:{webPort}";
var queryPort = builder.Configuration.GetValue("LocalPorts:Query", modelPort + 2);
var queryOrigin = $"http://localhost:{queryPort}";
var controlPort = builder.Configuration.GetValue("LocalPorts:Control", modelPort + 3);
var issuer = $"{identityOrigin}/realms/pricehorizon";

var identity = builder.AddContainer("identity", "quay.io/keycloak/keycloak", "26.8.2")
    .WithBindMount("realm", "/opt/keycloak/data/import", isReadOnly: true)
    .WithArgs("start-dev", "--import-realm")
    .WithEnvironment("MODEL_CALLER_SECRET", clientSecret)
    .WithEnvironment("MATERIALIZATION_SECRET", workerSecret)
    .WithEnvironment("QUERY_INFERENCE_SECRET", queryInferenceSecret)
    .WithEnvironment("LOCAL_QUERY_PERSON_PASSWORD", queryPersonPassword)
    .WithEnvironment("LOCAL_QUERY_TEST_CLIENT_SECRET", queryTestClientSecret)
    .WithEnvironment("LOCAL_SUPPORT_PASSWORD", supportPassword)
    .WithEnvironment("LOCAL_IDENTITY_ADMIN_PASSWORD", identityAdminPassword)
    .WithEnvironment("LOCAL_CONTROL_ADMIN_PASSWORD", adminPassword)
    .WithEnvironment("LOCAL_CONTROL_CLIENT_SECRET", adminClientSecret)
    .WithEnvironment("LOCAL_CONTROL_WORKLOAD_SECRET", controlWorkloadSecret)
    .WithEnvironment("KC_HOSTNAME", identityOrigin)
    .WithEnvironment("LOCAL_WEB_ORIGIN", webOrigin)
    .WithHttpEndpoint(port: identityPort, targetPort: 8080, name: "http")
    .WithHttpHealthCheck("/realms/pricehorizon/.well-known/openid-configuration");

var model = builder.AddContainer("model-service", "pricehorizon/model-service", "latest")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("MODEL_WORKLOADS", "local-model-caller,query-inference,materialization")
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
    .WithEntrypoint("sh")
    .WithArgs("-ec", """
        # A fresh host generates fresh credentials. Rotate them on the private
        # Unix socket before accepting network connections to an existing cluster.
        if test -s "$PGDATA/PG_VERSION"; then
          gosu postgres pg_ctl -D "$PGDATA" -o "-c listen_addresses='' -k /tmp" -w start
          gosu postgres psql -h /tmp -v ON_ERROR_STOP=1 -d pricehorizon <<'SQL'
        BEGIN;
        \getenv password POSTGRES_PASSWORD
        ALTER ROLE "postgres" PASSWORD :'password';
        \getenv password MATERIALIZATION_DB_PASSWORD
        ALTER ROLE "materialization" PASSWORD :'password';
        \getenv password DEMO_VECTOR_PASSWORD
        ALTER ROLE "vector_demo-unit" PASSWORD :'password';
        \getenv password OTHER_VECTOR_PASSWORD
        ALTER ROLE "vector_other-unit" PASSWORD :'password';
        \getenv password QUERY_DB_PASSWORD
        ALTER ROLE "scheduled_query" PASSWORD :'password';
        \getenv password INTAKE_DB_PASSWORD
        ALTER ROLE "intake_query" PASSWORD :'password';
        \getenv password CONTROL_DB_PASSWORD
        ALTER ROLE "control_plane_reader" PASSWORD :'password';
        SELECT to_regclass('control_plane.routing_source') IS NULL AS upgrade_routing \gset
        CREATE OR REPLACE VIEW query_intake.source_units AS SELECT code FROM control_plane.business_unit;
        GRANT USAGE ON SCHEMA query_intake TO materialization;
        GRANT SELECT ON query_intake.source_units TO materialization;
        \i /opt/identity.sql
        \i /opt/unit-administration.sql
        \i /opt/accuracy.sql
        \i /opt/routing-schema.sql
        \i /docker-entrypoint-initdb.d/06-routing.sql
        \i /docker-entrypoint-initdb.d/07-operations.sql
        \if :upgrade_routing
        SELECT control_plane.migrate_routes(false, '[]');
        \endif
        COMMIT;
        SQL
          gosu postgres pg_ctl -D "$PGDATA" -m fast -w stop
        fi
        exec docker-entrypoint.sh postgres
        """.Replace("\r", ""))
    .WithBindMount("../backend/control-plane-service/operations.sql", "/docker-entrypoint-initdb.d/07-operations.sql", isReadOnly: true)
    .WithBindMount("postgres/publication-writer.sql", "/docker-entrypoint-initdb.d/00-publication-writer.sql", isReadOnly: true)
    .WithBindMount("../backend/control-plane-service/unit-administration.sql", "/opt/unit-administration.sql", isReadOnly: true)
    .WithBindMount("../backend/control-plane-service/identity.sql", "/opt/identity.sql", isReadOnly: true)
    .WithBindMount("../backend/control-plane-service/claim-mapping.sql", "/docker-entrypoint-initdb.d/02-claim-mapping.sql", isReadOnly: true)
    .WithBindMount("../backend/control-plane-service/routing-schema.sql", "/opt/routing-schema.sql", isReadOnly: true)
    .WithBindMount("../backend/control-plane-service/routing.sql", "/docker-entrypoint-initdb.d/06-routing.sql", isReadOnly: true)
    .WithBindMount("../backend/control-plane-service/installation.sql", "/docker-entrypoint-initdb.d/02-installation.sql", isReadOnly: true)
    .WithBindMount("postgres/control-plane-local.sql", "/docker-entrypoint-initdb.d/03-control-plane.sql", isReadOnly: true)
    .WithBindMount("postgres/query-reader.sql", "/docker-entrypoint-initdb.d/01-query-reader.sql", isReadOnly: true)
    .WithBindMount("../backend/query-service/intake.sql", "/docker-entrypoint-initdb.d/04-intake.sql", isReadOnly: true)
    .WithBindMount("../backend/query-service/accuracy.sql", "/opt/accuracy.sql", isReadOnly: true)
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
if (installed)
    database.WithVolume("pricehorizon-publication-data", "/var/lib/postgresql");

var interpreter = builder.AddContainer("question-interpreter", "ollama/ollama", "0.40.18")
    .WithVolume("pricehorizon-intake-models", "/root/.ollama")
    .WithHttpEndpoint(targetPort: 11434, name: "http");

// @app-spec specs/application/product/logging-and-traceability.md § Logging and Traceability § Application Log
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance
var localSink = Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(32));
var spool = Directory.CreateTempSubdirectory("pricehorizon-signals-");
var clientPort = builder.Configuration.GetValue<int?>("Diagnostics:LocalOtlpPort");
if (clientPort is < 1 or > 65535) throw new InvalidOperationException("Invalid local OTLP port.");
var destination = clientPort is int port ? $"http://host.docker.internal:{port}" : "http://control-plane-service:8080/internal";
var signalKey = Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(32));
builder.AddContainer("local-collector", "otel/opentelemetry-collector-contrib", "0.166.0")
    .WithBindMount("collector.yaml", "/etc/pricehorizon.yaml", isReadOnly: true)
    .WithBindMount(spool.FullName, "/signals", isReadOnly: true)
    .WithEnvironment("LOCAL_OTLP_ENDPOINT", destination)
    .WithEnvironment("LOCAL_SINK", clientPort == null ? localSink : "client")
    .WithArgs("--config=/etc/pricehorizon.yaml");

WithVault(builder.AddContainer("materialization", "pricehorizon/materialization", "latest"), workerVaultId)
    .WithEnvironment("ROUTING_AIR_GAPPED", builder.Configuration["Routing:AirGapped"] ?? "false")
    .WithEnvironment("ROUTING_PROVIDERS", builder.Configuration["Routing:Providers"] ?? "{}")
    .WithEnvironment("LOCAL_EMBEDDING_ORIGIN", interpreter.GetEndpoint("http"))
    .WithEnvironment("INTERPRETER_MODEL", interpreterModel)
    .WithEnvironment("SOURCE_EMBEDDING_MODEL", builder.Configuration["SourceEmbeddingModel"] ?? "nomic-embed-text")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithBindMount(spool.FullName, "/signals")
    .WithEnvironment("LOCAL_SIGNAL_KEY", signalKey)
    .WithEnvironment("DB_HOST", dbEndpoint.Property(EndpointProperty.Host))
    .WithEnvironment("DB_PORT", dbEndpoint.Property(EndpointProperty.Port))
    .WithEnvironment("TOKEN_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/token"))
    .WithEnvironment("INFERENCE_URL", ReferenceExpression.Create($"{model.GetEndpoint("http")}/inferences"))
    .WithEnvironment("LOCAL_IDENTITY_ORIGIN", identity.GetEndpoint("http"))
    .WithEnvironment("LOCAL_MODEL_ORIGIN", model.GetEndpoint("http"))
    .WithEnvironment("TEMPORAL_ADDRESS", ReferenceExpression.Create(
        $"{grpc.Property(EndpointProperty.Host)}:{grpc.Property(EndpointProperty.Port)}"))
    .WaitFor(database).WaitFor(temporal).WaitFor(model);

var query = WithVault(builder.AddContainer("query-service", "pricehorizon/query", "latest"), queryVaultId)
    .WithEnvironment("ASPNETCORE_ENVIRONMENT", "Development")
    .WithEnvironment("ROUTING_AIR_GAPPED", builder.Configuration["Routing:AirGapped"] ?? "false")
    .WithEnvironment("ROUTING_PROVIDERS", builder.Configuration["Routing:Providers"] ?? "{}")
    .WithEnvironment("QUERY_ISSUER", issuer)
    .WithEnvironment("QUERY_AUDIENCE", "pricehorizon-query-service")
    .WithEnvironment("QUERY_PERSON_CLIENT", "pricehorizon-web")
    .WithEnvironment("TOKEN_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/token"))
    .WithEnvironment("INFERENCE_URL", ReferenceExpression.Create($"{model.GetEndpoint("http")}/inferences"))
    .WithEnvironment("LOCAL_MODEL_ORIGIN", model.GetEndpoint("http"))
    .WithEnvironment("QUERY_APPLICATION_VERSION", "local-query-1")
    .WithEnvironment("LOCAL_IDENTITY_ORIGIN", identity.GetEndpoint("http"))
    .WithEnvironment("QUERY_JWKS_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/certs"))
    .WithEnvironment("WEB_ORIGIN", webOrigin)
    .WithEnvironment("LOCAL_EMBEDDING_ORIGIN", interpreter.GetEndpoint("http"))
    .WithEnvironment("INTERPRETER_MODEL", interpreterModel)
    .WithHttpEndpoint(port: queryPort, targetPort: 8080, name: "http")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithBindMount(spool.FullName, "/signals")
    .WithEnvironment("LOCAL_SIGNAL_KEY", signalKey)
    .WithEnvironment("DB_HOST", dbEndpoint.Property(EndpointProperty.Host))
    .WithEnvironment("DB_PORT", dbEndpoint.Property(EndpointProperty.Port))
    .WithHttpHealthCheck("/ready")
    .WithEnvironment("TEMPORAL_ADDRESS", ReferenceExpression.Create(
        $"{grpc.Property(EndpointProperty.Host)}:{grpc.Property(EndpointProperty.Port)}"))
    .WaitFor(database).WaitFor(temporal);

WithVault(builder.AddContainer("control-plane-service", "pricehorizon/control-plane", "latest"), controlVaultId)
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("ASPNETCORE_ENVIRONMENT", "Development")
    .WithEnvironment("VAULT_EMERGENCY_ID", emergencyVaultId)
    .WithEnvironment("CONTROL_INTROSPECTION", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/token/introspect"))
    .WithEnvironment("CONTROL_ISSUER", issuer)
    .WithEnvironment("CONTROL_AUDIENCE", "pricehorizon-control-plane")
    .WithEnvironment("CONTROL_PERSON_CLIENT", "local-control-person")
    .WithEnvironment("CONTROL_GROUP_CLAIM", "groups")
    .WithEnvironment("CONTROL_WEB_CLIENT", "pricehorizon-administration")
    .WithEnvironment("CONTROL_WEB_ORIGIN", webOrigin)
    .WithEnvironment("LOCAL_IDENTITY_ORIGIN", identity.GetEndpoint("http"))
    .WithEnvironment("INTERPRETER_MODEL", interpreterModel)
    .WithEnvironment("ROUTING_AIR_GAPPED", builder.Configuration["Routing:AirGapped"] ?? "false")
    .WithEnvironment("CONTROL_JWKS_URL", ReferenceExpression.Create(
        $"{identity.GetEndpoint("http")}/realms/pricehorizon/protocol/openid-connect/certs"))
    .WithBindMount(spool.FullName, "/signals")
    .WithEnvironment("LOCAL_SIGNAL_KEY", signalKey)
    .WithEnvironment("DB_HOST", dbEndpoint.Property(EndpointProperty.Host))
    .WithEnvironment("DB_PORT", dbEndpoint.Property(EndpointProperty.Port))
    .WithEnvironment("DB_USER", "control_plane_reader")
    .WithEnvironment("TEMPORAL_ADDRESS", ReferenceExpression.Create(
        $"{grpc.Property(EndpointProperty.Host)}:{grpc.Property(EndpointProperty.Port)}"))
    .WithEnvironment("LOCAL_SINK", clientPort == null ? localSink : "")
    .WithEnvironment("LOCAL_MODEL_RUNTIME", interpreter.GetEndpoint("http"))
    .WithHttpEndpoint(port: controlPort, targetPort: 8080, name: "http")
    .WithHttpHealthCheck("/ready")
    .WaitFor(database).WaitFor(temporal);

builder.AddContainer("web", "pricehorizon/web", "latest")
    .WithImagePullPolicy(ImagePullPolicy.Never)
    .WithEnvironment("CONTROL_ORIGIN", "http://localhost:" + controlPort)
    .WithEnvironment("QUERY_ORIGIN", queryOrigin)
    .WithEnvironment("OIDC_AUTHORITY", issuer)
    .WithHttpEndpoint(port: webPort, targetPort: 8080, name: "http")
    .WaitFor(query).WaitFor(identity);

try { builder.Build().Run(); }
finally
{
    try
    {
        foreach (var file in spool.EnumerateFiles("*.json")) file.Delete();
        spool.Delete();
    }
    catch (IOException) { Console.Error.WriteLine("Local diagnostic spool still in use."); }
}

IResourceBuilder<ParameterResource> LocalSecret(string name)
{
    var value = builder.Configuration[$"Parameters:{name}"] ??
        Convert.ToHexString(System.Security.Cryptography.RandomNumberGenerator.GetBytes(32));
    return builder.AddParameter(name, () => value, secret: true);
}

public sealed class ForecastAppHost { }
