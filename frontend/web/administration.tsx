import React, { useEffect, useState } from "react";
import { History } from "./history";
import { UnitAdministration } from "./unit-administration";
import { UserManager } from "oidc-client-ts";

// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
export async function administrationSession() {
  const config = await (await fetch("/config.json")).json();
  const manager = new UserManager({
    authority: config.authority,
    client_id: "pricehorizon-administration",
    response_type: "code",
    scope: "openid",
    redirect_uri: location.origin + "/administration",
    post_logout_redirect_uri: location.origin + "/",
  });
  if (new URLSearchParams(location.search).has("code")) {
    await manager.signinRedirectCallback();
    history.replaceState({}, "", "/administration");
  }
  const user = await manager.getUser();
  return {
    manager,
    user,
    endpoint: config.control + "/identity-configuration",
  };
}

const roles = {
  query_user: "Query user",
  control_plane_admin: "Control plane admin",
  register_business_unit: "Unit registration only",
  identity_admin: "Identity admin",
  platform_admin: "Platform admin",
};
type Grant = {
  resourceId: string;
  claimValue: string;
  businessUnit: string | null;
  role: Exclude<keyof typeof roles, "register_business_unit">;
  installationPermission: "register_business_unit" | null;
};
type Configuration = {
  revision: string;
  businessUnits: string[];
  mappings: Grant[];
};
type Change = { key: string; body: string };

// @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
export function GrantSummary({ grant: g }: { grant: Grant }) {
  return (
    <>
      {" "}
      <strong>{g.claimValue}</strong>
      <p>
        {roles[g.installationPermission ?? g.role]} ·{" "}
        {g.businessUnit ?? "Installation"}
      </p>
    </>
  );
}

// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
export function submitMapping(endpoint: string, token: string, change: Change) {
  return fetch(endpoint, {
    method: "PATCH",
    headers: {
      Authorization: "Bearer " + token,
      "Content-Type": "application/json",
      "Idempotency-Key": change.key,
    },
    body: change.body,
  });
}

// @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
// @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Retry decision
export function Administration({
  manager,
  user,
  endpoint,
}: Awaited<ReturnType<typeof administrationSession>>) {
  const [config, setConfig] = useState<Configuration>();
  const [selected, select] = useState<Grant>();
  const [claim, setClaim] = useState("");
  const [role, setRole] = useState<keyof typeof roles>("query_user");
  const [unit, setUnit] = useState("");
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");
  const [retry, setRetry] = useState<Change>();
  const [expired, setExpired] = useState(user?.expired);
  const needsUnit = role === "query_user" || role === "control_plane_admin";

  function edit(grant?: Grant) {
    select(grant);
    setClaim(grant?.claimValue ?? "");
    setRole(grant?.installationPermission ?? grant?.role ?? "query_user");
    setUnit(grant?.businessUnit ?? "");
  }

  async function load(change?: Change) {
    if (!user || user.expired) {
      setExpired(true);
      return;
    }
    setBusy(true);
    setMessage("");
    setRetry(undefined);
    const headers = { Authorization: "Bearer " + user.access_token };
    let pending = change;
    try {
      if (change) {
        const response = await submitMapping(
          endpoint,
          user.access_token,
          change,
        );
        if (response.status === 503) throw Error();
        pending = undefined;
        if (response.status === 401) {
          setExpired(true);
          return;
        }
        if (response.status === 403) {
          setConfig(undefined);
          edit();
          setMessage("Identity admin access required.");
          return;
        }
        if (!response.ok && response.status !== 409) {
          setMessage(
            "Could not save this mapping. Check the claim, permission and business unit.",
          );
          return;
        }
        edit();
        setMessage(
          response.ok
            ? "Mapping saved."
            : "Mapping conflict. Check the refreshed grants before editing again.",
        );
      }
      const response = await fetch(endpoint, { headers, cache: "no-store" });
      if (!response.ok) {
        setConfig(undefined);
        edit();
        if (response.status === 401) setExpired(true);
        setMessage(
          response.status === 403
            ? "Identity admin access required."
            : "Could not load current grants.",
        );
        return;
      }
      setConfig(await response.json());
    } catch {
      setRetry(pending);
      setConfig(undefined);
      edit();
      setMessage(
        pending
          ? "Save could not be confirmed. Retry the same change or reload to check its outcome."
          : "Could not load current grants.",
      );
    } finally {
      setBusy(false);
    }
  }
  useEffect(() => {
    void load();
    return manager.events.addAccessTokenExpired(() => setExpired(true));
  }, []);

  function submit() {
    if (!config || busy) return;
    const target = selected ? { resourceId: selected.resourceId } : {};
    const value = {
      claimValue: claim.trim(),
      role: role === "register_business_unit" ? "control_plane_admin" : role,
      ...(needsUnit ? { businessUnit: unit } : {}),
      ...(role === "register_business_unit"
        ? { installationPermission: role }
        : {}),
    };
    void load({
      key: crypto.randomUUID(),
      body: JSON.stringify({
        revision: config.revision,
        action: selected ? "correct" : "grant",
        ...target,
        ...value,
      }),
    });
  }

  return (
    <main className="identity">
      <header>
        PriceHorizon{" "}
        <a className="admin-link" href="/">
          Questions
        </a>
      </header>
      <h1>Identity administration</h1>
      {!user || expired ? (
        <button onClick={() => void manager.signinRedirect()}>
          Sign in to administration
        </button>
      ) : (
        <>
          <p>
            Map identity provider groups to permissions. Changes apply on the
            next request.
          </p>
          {message && <p role="status">{message}</p>}
          {retry && (
            <button disabled={busy} onClick={() => void load(retry)}>
              Retry change
            </button>
          )}
          <button
            disabled={busy}
            onClick={() => {
              edit();
              void load();
            }}
          >
            Reload grants
          </button>
          {config && (
            <div className="grant-layout">
              <form
                onSubmit={(event) => {
                  event.preventDefault();
                  submit();
                }}
              >
                <h2>{selected ? "Edit grant" : "New grant"}</h2>
                <fieldset disabled={busy}>
                  <label>
                    Group claim
                    <input
                      required
                      maxLength={256}
                      value={claim}
                      onChange={(e) => setClaim(e.target.value)}
                    />
                  </label>
                  <label>
                    Permission
                    <select
                      value={role}
                      onChange={(e) =>
                        setRole(e.target.value as keyof typeof roles)
                      }
                    >
                      {Object.entries(roles).map(([id, label]) => (
                        <option key={id} value={id}>
                          {label}
                        </option>
                      ))}
                    </select>
                  </label>
                  {needsUnit ? (
                    <label>
                      Business unit
                      <select
                        required
                        value={unit}
                        onChange={(e) => setUnit(e.target.value)}
                      >
                        <option value="">Choose a unit</option>
                        {config.businessUnits.map((code) => (
                          <option key={code}>{code}</option>
                        ))}
                      </select>
                    </label>
                  ) : (
                    <p>
                      Installation-wide permission. Grants no unit membership.
                    </p>
                  )}
                  <button type="submit" disabled={!claim.trim()}>
                    {selected ? "Save correction" : "Grant access"}
                  </button>
                  {selected && (
                    <button type="button" onClick={() => edit()}>
                      Cancel
                    </button>
                  )}
                </fieldset>
              </form>
              <section aria-label="Current grants">
                <h2>Current grants</h2>
                {config.mappings.map((g) => (
                  <article key={g.resourceId}>
                    <GrantSummary grant={g} />
                    <button disabled={busy} onClick={() => edit(g)}>
                      Edit
                    </button>
                    <button
                      disabled={busy}
                      onClick={() => {
                        if (
                          confirm(
                            "Withdraw this grant for " + g.claimValue + "?",
                          )
                        ) {
                          void load({
                            key: crypto.randomUUID(),
                            body: JSON.stringify({
                              revision: config.revision,
                              action: "withdraw",
                              resourceId: g.resourceId,
                            }),
                          });
                        }
                      }}
                    >
                      Withdraw
                    </button>
                  </article>
                ))}
              </section>
            </div>
          )}
          <History
            key={user.access_token}
            base={endpoint.replace(/\/identity-configuration$/, "")}
            token={user.access_token}
          />
          <UnitAdministration
            base={endpoint.replace(/\/identity-configuration$/, "")}
            token={user.access_token}
          />
          <button onClick={() => void manager.signoutRedirect()}>
            Sign out
          </button>
        </>
      )}
    </main>
  );
}
