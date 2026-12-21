using System.Security.Claims;
using Npgsql;

namespace PriceHorizon.ControlPlane;

internal sealed class RefreshAuthorization(string personClient, string groupClaim)
{
    // @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
    // @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated
    public async Task<bool> PermitsAsync(ClaimsPrincipal person, string unit, NpgsqlDataSource source, CancellationToken ct)
    {
        // The configured interactive client cannot issue service-account credentials.
        if (!person.HasClaim("azp", personClient) || !person.HasClaim("typ", "Bearer") ||
            string.IsNullOrWhiteSpace(person.FindFirst("sub")?.Value)) return false;
        var groups = person.FindAll(groupClaim).Select(c => c.Value).ToArray();
        if (groups.Length == 0) return false;
        await using var query = source.CreateCommand("""
            SELECT EXISTS (SELECT FROM control_plane.unit_claim_mapping m
                JOIN control_plane.business_unit u ON u.id=m.business_unit_id
                WHERE u.code=$1 AND m.role='control_plane_admin' AND m.claim_value=ANY($2))
            """);
        query.Parameters.AddWithValue(unit);
        query.Parameters.AddWithValue(groups);
        return (bool)(await query.ExecuteScalarAsync(ct))!;
    }
}
