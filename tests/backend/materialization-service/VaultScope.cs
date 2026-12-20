using PriceHorizon.Predict;
using Xunit;

public sealed class VaultScope
{
    // @app-spec specs/application/technical/project-structure.md § Project Structure
    // @app-spec specs/application/technical/secrets-management.md § Secrets management
    [Fact]
    public async Task ProviderAndCredentialScopeAreRequired()
    {
        Assert.Throws<InvalidOperationException>(() => new InstallationVault("materialization", _ => "unknown"));
        using var vault = new InstallationVault("materialization", name => name switch
        {
            "VAULT_PROVIDER" => "OpenBao",
            "VAULT_ADDRESS" => "https://vault.invalid",
            _ => "test"
        });
        await Assert.ThrowsAsync<ArgumentException>(() => vault.ReadAsync("../emergency/local-support", TestContext.Current.CancellationToken));
        await Assert.ThrowsAsync<ArgumentException>(() => vault.ReadAsync("database", TestContext.Current.CancellationToken, 0));
    }
}
