using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.IdentityModel.Protocols;
using Microsoft.IdentityModel.Protocols.OpenIdConnect;
using Microsoft.IdentityModel.Tokens;
using Npgsql;
using PriceHorizon.ControlPlane;
using Temporalio.Client;

var builder = WebApplication.CreateBuilder(args);
string Setting(string key) => builder.Configuration[key] ?? throw new InvalidOperationException($"Missing {key}.");
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
using var vault = new PriceHorizon.Predict.InstallationVault("control", Environment.GetEnvironmentVariable);
var databasePassword = await vault.StartupAsync("database");
var issuer = new Uri(Setting("CONTROL_ISSUER"));
var keys = new Uri(Setting("CONTROL_JWKS_URL"));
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
        ValidIssuer = issuer.AbsoluteUri, ValidAudience = Setting("CONTROL_AUDIENCE"),
        ValidateIssuer = true, ValidateAudience = true, ValidateLifetime = true, ValidateIssuerSigningKey = true,
        ValidAlgorithms = [SecurityAlgorithms.RsaSha256], ClockSkew = TimeSpan.Zero
    };
});
builder.Services.AddSingleton(NpgsqlDataSource.Create(new NpgsqlConnectionStringBuilder
{
    Host = Setting("DB_HOST"), Port = int.Parse(Setting("DB_PORT")), Username = Setting("DB_USER"),
    Password = databasePassword, Database = "pricehorizon"
}.ConnectionString));
builder.Services.AddSingleton<ITemporalClient>(await TemporalClient.ConnectAsync(new(Setting("TEMPORAL_ADDRESS"))));
builder.Services.AddSingleton(vault);
builder.Services.AddSingleton(new RefreshAuthorization(Setting("CONTROL_PERSON_CLIENT"), Setting("CONTROL_GROUP_CLAIM"), Setting("CONTROL_WEB_CLIENT")));
var introspection = new Uri(Setting("CONTROL_INTROSPECTION"));
if (introspection.Scheme != "https" && !(local && introspection.GetLeftPart(UriPartial.Authority) == Setting("LOCAL_IDENTITY_ORIGIN").TrimEnd('/')))
    throw new InvalidOperationException("Provider verification requires trusted transport.");
using var provider = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false })
    { BaseAddress = introspection, Timeout = TimeSpan.FromSeconds(5) };
using var emergency = new PriceHorizon.Predict.InstallationVault("emergency", Environment.GetEnvironmentVariable);
await emergency.VerifyIsolationAsync();
builder.Services.AddSingleton(services => new InstallationAccess(services.GetRequiredService<NpgsqlDataSource>(),
    builder.Configuration, provider, vault, emergency));
builder.Services.AddHostedService<RouteRecorder>();
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
var webOrigin = Setting("CONTROL_WEB_ORIGIN");
if (!local && new Uri(webOrigin).Scheme != "https")
    throw new InvalidOperationException("Administration requires a secure web origin.");
builder.Services.AddCors(options => options.AddPolicy("administration", policy => policy
    .WithOrigins(webOrigin).WithMethods("GET", "PATCH", "POST", "PUT")
    .WithHeaders("Authorization", "Content-Type", "Idempotency-Key")));
var app = builder.Build();
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
app.Use(async (context, next) =>
{
    context.TraceIdentifier = Guid.NewGuid().ToString();
    context.Response.Headers["X-Request-ID"] = context.TraceIdentifier;
    using var scope = app.Logger.BeginScope("Request {RequestId}", context.TraceIdentifier);
    try
    {
        if (!context.Request.IsHttps && !local)
            await RefreshApi.Problem(context, 400, "https-required", "HTTPS required").ExecuteAsync(context);
        else
            await next();
    }
    catch (OperationCanceledException) when (context.RequestAborted.IsCancellationRequested) { throw; }
    catch (Exception ex) when (!context.Response.HasStarted)
    {
        app.Logger.LogError("Request failed with {ExceptionType}", ex.GetType().Name);
        await RefreshApi.Problem(context, 500, "internal-error", "Unexpected server failure").ExecuteAsync(context);
    }
    finally { app.Logger.LogInformation("HTTP request {RequestId} finished with status {Status}", context.TraceIdentifier, context.Response.StatusCode); }
});
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
app.UseStatusCodePages(async status =>
{
    var context = status.HttpContext;
    var (code, detail) = context.Response.StatusCode switch
    {
        404 => ("not-found", "Resource not found"),
        405 => ("method-not-allowed", "Method not allowed"),
        _ => ("http-error", "HTTP request failed")
    };
    await RefreshApi.Problem(context, context.Response.StatusCode, code, detail).ExecuteAsync(context);
});
app.UseCors();
app.UseAuthentication();
app.MapMethods("/unit-administration", ["GET", "POST"], UnitApi.Handle).RequireCors("administration");
app.MapMethods("/business-units/{unit}/configuration", ["GET", "PATCH"], UnitApi.Handle).RequireCors("administration");
app.MapMethods("/identity-configuration", ["GET", "PATCH"], IdentityApi.Handle).RequireCors("administration");
app.MapGet("/ready", () => Results.Ok());
app.MapGet("/openapi.json", () => SourceReviewApi.Describe(Path.Combine(app.Environment.ContentRootPath, "openapi.json")));
app.MapMethods("/business-units/{unit}/forecast-refresh", ["POST", "GET"], RefreshApi.Handle).RequireCors("administration");
app.MapPost("/support/sessions", (HttpContext context, InstallationAccess access, CancellationToken ct) => access.SignIn(context, ct));
app.MapGet("/installation/versions", (HttpContext context, InstallationAccess access, CancellationToken ct) => access.Versions(context, ct)).RequireCors("administration");
app.MapGet("/installation/model-routing", (HttpContext context, InstallationAccess access, CancellationToken ct) => access.Routing(context, ct)).RequireCors("administration");
app.MapGet("/business-units/{unit}/source-reviews", SourceReviewApi.Handle).RequireCors("administration");
app.MapPut("/business-units/{unit}/source-reviews/{id}", SourceReviewApi.Handle).RequireCors("administration");
app.Run();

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
