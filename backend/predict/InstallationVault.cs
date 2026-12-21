using System.Net.Http.Json;
using System.Text.Json;
using System.Text.RegularExpressions;

namespace PriceHorizon.Predict;

// @app-spec specs/application/technical/secrets-management.md § Secrets management
// @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
public sealed class InstallationVault : IDisposable
{
    private readonly HttpClient http;
    private readonly string role;
    private readonly string credential;

    public InstallationVault(string role, Func<string,string?> setting)
    {
        if (setting("VAULT_PROVIDER") != "OpenBao")
            throw new InvalidOperationException("Require OpenBao with encryption, scoped access, rotation, retrieval auditing and versioned reads.");
        var address = new Uri(setting("VAULT_ADDRESS") ?? throw new InvalidOperationException("Missing vault address."));
        var local = setting("VAULT_LOCAL_ASPIRE") == "Development" &&
            (address.IsLoopback || address.Host is "host.docker.internal" or "installation-vault" or "installation-vault.dev.internal") &&
            setting("VAULT_LOCAL_ORIGIN") == address.GetLeftPart(UriPartial.Authority);
        if (address.Scheme != "https" && !(address.Scheme == "http" && local))
            throw new InvalidOperationException("Vault access requires HTTPS outside the local installation.");
        if (role is not ("control" or "materialization" or "query" or "emergency"))
            throw new InvalidOperationException("Unknown scoped vault identity.");
        this.role = role;
        credential = setting(role == "emergency" ? "VAULT_EMERGENCY_ID" : "VAULT_SECRET_ID")
            ?? throw new InvalidOperationException("Missing vault workload identity.");
        http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false })
            { BaseAddress = address, Timeout = TimeSpan.FromSeconds(5) };
    }

    private async Task<JsonElement> GetAsync(string path, CancellationToken ct, HttpContent? content = null)
    {
        using var login = await http.PostAsJsonAsync("/v1/auth/approle/login", new { role_id = role, secret_id = credential }, ct);
        login.EnsureSuccessStatusCode();
        var auth = await login.Content.ReadFromJsonAsync<JsonElement>(ct);
        var policies = auth.GetProperty("auth").GetProperty("policies");
        if (policies.GetArrayLength() != 1 || policies[0].GetString() != role)
            throw new InvalidDataException("Missing scoped vault access.");
        using var request = new HttpRequestMessage(content == null ? HttpMethod.Get : HttpMethod.Post, path) { Content = content };
        request.Headers.Add("X-Vault-Token", auth.GetProperty("auth").GetProperty("client_token").GetString());
        using var response = await http.SendAsync(request, ct);
        response.EnsureSuccessStatusCode();
        return (await response.Content.ReadFromJsonAsync<JsonElement>(ct)).GetProperty("data");
    }

    public async Task<string> ReadAsync(string name, CancellationToken ct, int? version = null)
    {
        if (!Regex.IsMatch(name, @"\A[a-z0-9_-]+\z") || version is <= 0)
            throw new ArgumentException("Invalid credential reference.");
        var suffix = version is null ? "" : $"?version={version}";
        var record = await GetAsync($"/v1/secret/data/{role}/{name}{suffix}", ct);
        if (version.HasValue && record.GetProperty("metadata").GetProperty("version").GetInt32() != version)
            throw new InvalidDataException("Unexpected credential version.");
        return record.GetProperty("data").GetProperty("value").GetString() is { Length: > 0 } value
            ? value : throw new InvalidDataException("Empty vault credential.");
    }

    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    private static string Connector(string unit, Guid binding)
    {
        if (!Regex.IsMatch(unit, @"\A[a-zA-Z0-9_-]+\z")) throw new ArgumentException("Invalid connector unit.");
        return $"/v1/secret/data/connectors/{unit}/scantrack/{binding:N}";
    }

    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    public async Task<string> StageConnectorAsync(string unit, string secret, CancellationToken ct)
    {
        if (role != "control") throw new InvalidOperationException("Requires connector management.");
        var binding = Guid.NewGuid();
        using var body = JsonContent.Create(new { options = new { cas = 0 }, data = new { value = secret } });
        var staged = await GetAsync(Connector(unit, binding), ct, body);
        if (staged.GetProperty("version").GetInt32() != 1) throw new InvalidDataException("Unexpected version.");
        return binding.ToString("N");
    }

    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    public async Task<string> ConnectorAsync(string unit, string binding, CancellationToken ct)
    {
        if (role is not ("control" or "materialization")) throw new InvalidOperationException("Requires connector access.");
        var record = await GetAsync(Connector(unit, Guid.ParseExact(binding, "N")) + "?version=1", ct);
        if (record.GetProperty("metadata").GetProperty("version").GetInt32() != 1)
            throw new InvalidDataException("Unexpected version.");
        return record.GetProperty("data").GetProperty("value").GetString() is { Length: > 0 } value
            ? value : throw new InvalidDataException("Missing connector credential.");
    }

    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    public async Task<bool> MatchesConnectorAsync(string unit, string binding, string supplied, CancellationToken ct)
    {
        var saved = await ConnectorAsync(unit, binding, ct);
        return System.Security.Cryptography.CryptographicOperations.FixedTimeEquals(
            System.Text.Encoding.UTF8.GetBytes(saved), System.Text.Encoding.UTF8.GetBytes(supplied));
    }

    public async Task VerifyIsolationAsync()
    {
        for (var attempt = 0; ; attempt++)
        {
            var guarantee = "vault retrieval audit trail";
            try
            {
                // OpenBao's unsealed barrier encrypts stored data. Verify live auditing,
                // role isolation and KV v2 rotation against the selected installation.
                var devices = await GetAsync("/v1/sys/audit", CancellationToken.None);
                if (!devices.EnumerateObject().Any())
                    throw new InvalidOperationException("Missing vault retrieval audit trail.");
                // Verify the full policy, including paths for units added after bootstrap.
                guarantee = "scoped vault access";
                var policy = await GetAsync($"/v1/sys/policies/acl/{role}", CancellationToken.None);
                var expected = $$"""
                    path "sys/audit" { capabilities = ["read", "sudo"] }
                    path "sys/policies/acl/{{role}}" { capabilities = ["read"] }
                    path "secret/data/{{role}}/*" { capabilities = ["read"] }
                    """;
                expected += role switch
                {
                    "control" => "\npath \"secret/data/connectors/*\" { capabilities = [\"create\", \"read\", \"update\"] }",
                    "materialization" => "\npath \"secret/data/connectors/*\" { capabilities = [\"read\"] }",
                    _ => ""
                };
                if (policy.GetProperty("policy").GetString()?.Trim().ReplaceLineEndings() != expected.ReplaceLineEndings())
                    throw new InvalidOperationException("Missing scoped vault access.");
                return;
            }
            catch (HttpRequestException error) when (attempt < 20 && error.StatusCode != System.Net.HttpStatusCode.Forbidden)
            {
                await Task.Delay(500);
            }
            catch (InvalidDataException)
            {
                throw new InvalidOperationException("Cannot verify scoped vault access.");
            }
            catch (Exception error) when (error is HttpRequestException or OperationCanceledException or JsonException
                                          or KeyNotFoundException or InvalidOperationException)
            {
                throw new InvalidOperationException($"Cannot verify {guarantee}.");
            }
        }
    }

    public async Task<string> StartupAsync(string name)
    {
        await VerifyIsolationAsync();
        for (var attempt = 0; ; attempt++)
        {
            try
            {
                var current = await GetAsync($"/v1/secret/data/{role}/{name}", CancellationToken.None);
                if (!current.TryGetProperty("metadata", out var metadata) ||
                    !metadata.TryGetProperty("version", out var version) || version.GetInt32() < 1)
                    throw new InvalidOperationException("Missing vault rotation or version-addressed reads.");
                return await ReadAsync(name, CancellationToken.None, version.GetInt32());
            }
            catch (HttpRequestException) when (attempt < 20) { await Task.Delay(500); }
            catch (Exception error) when (error is HttpRequestException or OperationCanceledException or JsonException
                                          or KeyNotFoundException or InvalidOperationException or FormatException or InvalidDataException)
            {
                throw new InvalidOperationException("Cannot verify scoped vault access, rotation or version-addressed reads.");
            }
        }
    }

    public void Dispose() => http.Dispose();
}
