using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.IdentityModel.Protocols;
using Microsoft.IdentityModel.Protocols.OpenIdConnect;
using Microsoft.IdentityModel.Tokens;
using Npgsql;
using PriceHorizon.Query;


var builder = WebApplication.CreateBuilder(args);
builder.Services.AddDataProtection();
builder.Services.AddMemoryCache();
// @app-spec specs/application/product/tenant-administration/application-log-control.md § Application Log Control
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path § Temporary business-unit logging
builder.Logging.AddFilter("PriceHorizon.UnitTraffic", LogLevel.Trace);
string Setting(string key) => builder.Configuration[key] ?? throw new InvalidOperationException($"Missing {key}.");
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
using var vault = new PriceHorizon.Predict.InstallationVault("query", Environment.GetEnvironmentVariable);
var databasePassword = await vault.StartupAsync("database");
var intakePassword = await vault.StartupAsync("intake");
var inferenceSecret = await vault.StartupAsync("inference");
var issuer = new Uri(Setting("QUERY_ISSUER"));
var keys = new Uri(Setting("QUERY_JWKS_URL"));
var local = builder.Environment.IsDevelopment() && issuer.IsLoopback &&
    Uri.TryCreate(builder.Configuration["LOCAL_IDENTITY_ORIGIN"], UriKind.Absolute, out var origin) &&
    Uri.Compare(keys, origin, UriComponents.SchemeAndServer, UriFormat.Unescaped, StringComparison.OrdinalIgnoreCase) == 0;
if (!local && (issuer.Scheme != "https" || keys.Scheme != "https"))
    throw new InvalidOperationException("Identity endpoints require HTTPS outside the local HTTP profile.");
var keyClient = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme).AddJwtBearer(options =>
{
    options.MapInboundClaims = false;
    options.ConfigurationManager = new ConfigurationManager<OpenIdConnectConfiguration>(keys.AbsoluteUri,
        new SigningKeys(issuer.AbsoluteUri), new HttpDocumentRetriever(keyClient) { RequireHttps = !local });
    options.TokenValidationParameters = new()
    {
        ValidIssuer = issuer.AbsoluteUri, ValidAudience = Setting("QUERY_AUDIENCE"),
        ValidateIssuer = true, ValidateAudience = true, ValidateLifetime = true, ValidateIssuerSigningKey = true,
        ValidAlgorithms = [SecurityAlgorithms.RsaSha256], ClockSkew = TimeSpan.Zero
    };
});
var connection = new NpgsqlConnectionStringBuilder
{
    Host = Setting("DB_HOST"),
    Port = int.Parse(Setting("DB_PORT")),
    Database = "pricehorizon",
    Username = "scheduled_query",
    Password = databasePassword
};
builder.Services.AddKeyedSingleton<NpgsqlDataSource>("scheduled", (_, _) => NpgsqlDataSource.Create(connection.ConnectionString));
var intakeConnection = new NpgsqlConnectionStringBuilder(connection.ConnectionString)
{
    Username = "intake_query", Password = intakePassword
};
builder.Services.AddSingleton(_ => NpgsqlDataSource.Create(intakeConnection.ConnectionString));
builder.Services.AddHostedService<ScheduledWorker>();
builder.Services.AddHttpClient("inference").ConfigurePrimaryHttpMessageHandler(() => new HttpClientHandler { AllowAutoRedirect = false });
builder.Services.AddSingleton<PriceHorizon.Predict.IModelInference>(services => new PriceHorizon.Predict.ModelClient(
    services.GetRequiredService<IHttpClientFactory>().CreateClient("inference"),
    new Uri(Setting("TOKEN_URL")), new Uri(Setting("INFERENCE_URL")), inferenceSecret,
    local ? new Uri(Setting("LOCAL_IDENTITY_ORIGIN")) : null, local ? new Uri(Setting("LOCAL_MODEL_ORIGIN")) : null, "query-inference"));
// @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
builder.Services.AddHttpClient("corpus", client =>
{
    client.BaseAddress = CorpusEndpoint.Resolve(local, builder.Configuration["LOCAL_EMBEDDING_ORIGIN"]);
    client.Timeout = TimeSpan.FromSeconds(20);
}).ConfigurePrimaryHttpMessageHandler(() => new HttpClientHandler { AllowAutoRedirect = false, UseProxy = false });
// @app-spec specs/application/technical/model-registry.md § Model registry
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
builder.Services.AddHttpClient("narrative", client =>
{
    client.BaseAddress = CorpusEndpoint.Resolve(local, builder.Configuration["LOCAL_EMBEDDING_ORIGIN"]);
    client.Timeout = TimeSpan.FromSeconds(15);
}).ConfigurePrimaryHttpMessageHandler(() => new HttpClientHandler { AllowAutoRedirect = false, UseProxy = false });
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § External model routing changes § External call authorization
// @app-spec specs/application/technical/model-registry.md § Model registry
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
builder.Services.AddSingleton<ExternalModels>();
builder.Services.AddHttpClient("external-model", client => client.Timeout = TimeSpan.FromSeconds(15))
    .ConfigurePrimaryHttpMessageHandler(() => new HttpClientHandler
        { AllowAutoRedirect = false, UseProxy = false, UseCookies = false });
builder.Services.AddHttpClient<QuestionInterpreter>(client =>
{
    client.BaseAddress = CorpusEndpoint.Resolve(local, builder.Configuration["LOCAL_EMBEDDING_ORIGIN"]);
    client.Timeout = TimeSpan.FromSeconds(30);
}).ConfigurePrimaryHttpMessageHandler(() => new HttpClientHandler { AllowAutoRedirect = false, UseProxy = false });
builder.Services.AddCors(options => options.AddDefaultPolicy(policy =>
    policy.WithOrigins(Setting("WEB_ORIGIN")).WithMethods("POST", "GET").WithHeaders("Authorization", "Content-Type")));
var app = builder.Build();
PriceHorizon.OperationalSignal.Database = app.Services.GetRequiredService<NpgsqlDataSource>();
app.UseCors();
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Operation result
app.Use(async (context, next) =>
{
    context.TraceIdentifier = Guid.NewGuid().ToString();
    context.Response.Headers["X-Request-ID"] = context.TraceIdentifier;
    context.Response.Headers.CacheControl = "no-store";
    using var scope = app.Logger.BeginScope("Request {RequestId}", context.TraceIdentifier);
    try { await next(); }
    catch (OperationCanceledException) when (context.RequestAborted.IsCancellationRequested) { throw; }
    catch (Exception error) when (!context.Response.HasStarted)
    {
        app.Logger.LogError("Question request {RequestId} failed with {Error}", context.TraceIdentifier, error.GetType().Name);
        var unavailable = error is NpgsqlException { IsTransient: true } or TimeoutException;
        await (unavailable
            ? IntakeApi.Problem(context, 503, "intake-unavailable", "Question service unavailable. Please try again.")
            : IntakeApi.Problem(context, 500, "internal-error", "The request could not be completed.")).ExecuteAsync(context);
    }
    finally { app.Logger.LogInformation("HTTP request finished with status {Status}", context.Response.StatusCode); }
});
app.UseStatusCodePages(async status =>
    await IntakeApi.Problem(status.HttpContext, status.HttpContext.Response.StatusCode, "request-failed", "Request failed").ExecuteAsync(status.HttpContext));
app.UseAuthentication();
app.MapGet("/accuracy-reports", AccuracyApi.Page);
app.MapGet("/ready", () => Results.Ok());
app.MapGet("/question-context", IntakeApi.Context);
app.MapPost("/questions", IntakeApi.Submit);
app.MapGet("/delivered-answers/{resourceId}", IntakeApi.Reopen);
app.MapPost("/delivered-answers/{resourceId}/receipt", IntakeApi.Confirm);
app.MapGet("/openapi.json", () => Results.File(Path.Combine(app.Environment.ContentRootPath, "openapi.json"), "application/json"));
app.Run();

internal static class CorpusEndpoint
{
    // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
    // @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
    internal static Uri Resolve(bool local, string? localOrigin)
    {
        if (!local) return new Uri("https://question-interpreter/");
        if (!Uri.TryCreate(localOrigin, UriKind.Absolute, out var origin) ||
            origin.Scheme is not ("http" or "https") || origin.Host is not ("question-interpreter" or "question-interpreter.dev.internal") ||
            origin.UserInfo.Length != 0 || origin.PathAndQuery != "/" || origin.Fragment.Length != 0)
            throw new InvalidOperationException("Expected the local Aspire embedding service.");
        return origin;
    }
}

internal sealed class SigningKeys(string issuer) : IConfigurationRetriever<OpenIdConnectConfiguration>
{
    public async Task<OpenIdConnectConfiguration> GetConfigurationAsync(string address, IDocumentRetriever retriever,
        CancellationToken cancel)
    {
        var config = new OpenIdConnectConfiguration { Issuer = issuer };
        var keys = new JsonWebKeySet(await retriever.GetDocumentAsync(address, cancel));
        foreach (var key in keys.GetSigningKeys()) config.SigningKeys.Add(key);
        return config;
    }
}
