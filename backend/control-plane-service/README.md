# Installation access in the local Aspire host

Start the normal Aspire installation with the rebuilt service images. The host starts the pinned OpenBao development image, initializes its audit device, and provisions scoped identities. Treat the local vault as disposable. It contains synthetic data and its audit file is local to its container. Use a customer-managed durable vault and encrypted connections outside this profile.

The standalone host keeps PostgreSQL in the Docker volume `pricehorizon-publication-data`. Each launch rotates generated database passwords over a private socket before opening network access. The vault consumes one-use provisioning files and removes them after seeding. The seed scripts run on the first initialization. In-process test hosts use disposable storage.

## Customer controls

Support starts disabled. The customer infrastructure operator can connect directly to the local publication database as its owner, including during a Keycloak outage. Use the database endpoint shown by Aspire. Run the corresponding statement to change the setting.

```sql
UPDATE control_plane.support_permission SET enabled = true;
```

To withdraw access, run the following statement. The database advances the generation on withdrawal. Restoring support requires a fresh operator sign-in.

```sql
UPDATE control_plane.support_permission SET enabled = false;
```

## Sign-in and inspection

Supply separate random values for the Aspire secret parameters `support-password` and `emergency-password` for a repeatable local exercise. Otherwise the host generates them. Keep them out of source control and logs.

1. With support enabled, authenticate the named `local-support` operator through the local Keycloak realm. Send the resulting Control Plane bearer token to `POST /support/sessions`.
2. During an actual provider outage, the same endpoint accepts a JSON body with `operator` set to `local-support` and `credential` set to the emergency secret. A reachable provider rejecting a token denies access.
3. Use the returned opaque access token as the bearer credential for `GET /installation/versions`. Sessions expire after 15 minutes. The read records the operator and time before returning the pinned versions. Client administrators can use their Control Plane token independently.
4. Withdraw support and retry the old session. Verify denial before and after restoration. The infrastructure operator can inspect `control_plane.support_audit` without exposing credentials.

Run `dotnet test tests/backend/control-plane-service` for the hosted contracts. They use isolated test credentials and do not require an external model provider.
