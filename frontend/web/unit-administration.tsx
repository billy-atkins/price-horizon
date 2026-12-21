import React, { useEffect, useState } from "react";

type Access = { registration: boolean; units: string[] };
type Snapshot = {
  revision: string;
  config: {
    name: string;
    enabled?: boolean;
    effectiveDetail: string;
    expires?: string;
    settings: Record<string, unknown>;
    terms: Record<string, string[]>;
    competitors?: string[];
    names?: Record<string, string>;
    retired?: Record<string, boolean>;
  };
};
type Review = {
  resourceId: string;
  kind: string;
  state: string;
  evidence: { targets?: string[]; confirmable?: boolean; currency?: string };
  decision: unknown;
};
type Change = { url: string; method: string; body?: string; key: string };
const actions = {
  stablePrice: "Stable price threshold",
  label: "Position label",
  materiality: "Materiality",
  alias: "Measure alias",
  rename: "Rename competitor",
  retire: "Retire competitor",
  geography: "Register geography",
  diagnostics: "Temporary logging",
  enable: "Enable ScanTrack",
  rotate: "Rotate ScanTrack credential",
  disable: "Disable ScanTrack",
};
type Action = keyof typeof actions;

// @app-spec specs/application/product/tenant-administration/application-log-control.md § Application Log Control
// @app-spec specs/application/product/tenant-administration/business-unit-settings.md § Business Unit Settings
// @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
// @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
export function UnitFields({
  action,
  config,
}: {
  action: Action;
  config: Snapshot["config"];
}) {
  switch (action) {
    case "stablePrice":
      return (
        <label>
          Stable share (0 to 1)
          <input
            required
            name="value"
            type="number"
            min="0"
            max="1"
            step="any"
          />
        </label>
      );
    case "label":
      return (
        <>
          <label>
            Position
            <select name="field">
              {["Hold", "Match", "Close the Gap", "Diverge"].map((f) => (
                <option key={f}>{f}</option>
              ))}
            </select>
          </label>
          <label>
            Display label
            <input required name="value" />
          </label>
        </>
      );
    case "materiality":
      return (
        <>
          <label>
            Measure
            <select name="field">
              {[
                "share",
                "relative_price_index",
                "price_gap",
                "volume",
                "category_growth",
                "revenue",
                "margin",
              ].map((f) => (
                <option key={f}>{f}</option>
              ))}
            </select>
          </label>
          <label>
            Threshold (up to 2 points for share or index, 0.02 otherwise)
            <input
              required
              type="number"
              min="0"
              max="2"
              step="any"
              name="value"
            />
          </label>
        </>
      );
    case "alias":
      return (
        <>
          <label>
            Existing measure
            <select required name="term">
              {Object.keys(config.terms ?? {}).map((t) => (
                <option key={t}>{t}</option>
              ))}
            </select>
          </label>
          <label>
            Local alias
            <input name="alias" required />
          </label>
        </>
      );
    case "rename":
    case "retire":
      return (
        <>
          <label>
            Competitor
            <select required name="competitor">
              {config.competitors?.map((c) => (
                <option key={c} value={c}>
                  {config.names?.[c] ?? c}
                </option>
              ))}
            </select>
          </label>
          {action === "rename" ? (
            <label>
              New name
              <input required name="name" />
            </label>
          ) : (
            <p>
              The next complete publication will retire all brands for this
              competitor.
            </p>
          )}
        </>
      );
    case "geography":
      return (
        <>
          <label>
            Source
            <input required name="source" />
          </label>
          <label>
            Incoming code
            <input required name="code" />
          </label>
          <label>
            Existing market
            <input required name="market" />
          </label>
        </>
      );
    case "diagnostics":
      return (
        <label>
          Logging detail for 30 minutes
          <select name="detail">
            <option>debug</option>
            <option>trace</option>
          </select>
        </label>
      );
    default:
      return (
        <>
          <input type="hidden" name="connector" value="ScanTrack" />
          {action !== "disable" && (
            <label>
              New ScanTrack credential
              <input
                autoComplete="new-password"
                type="password"
                name="credential"
                required
                maxLength={4096}
              />
            </label>
          )}
        </>
      );
  }
}

// @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
// @app-spec specs/application/product/tenant-administration/reference-data-management.md § Reference Data Management
// @app-spec specs/application/product/tenant-administration/review-queues.md § Review Queues
// @app-spec specs/application/technical/control-plane-service/control-plane.md § Control Plane § Configuration change path
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
export function UnitAdministration({
  base,
  token,
}: {
  base: string;
  token: string;
}) {
  const [access, setAccess] = useState<Access>(),
    [unit, setUnit] = useState(""),
    [snapshot, setSnapshot] = useState<Snapshot>(),
    [reviews, setReviews] = useState<Review[]>([]),
    [busy, setBusy] = useState(false),
    [message, setMessage] = useState(""),
    [retry, setRetry] = useState<Change>(),
    [action, select] = useState<Action>("stablePrice"),
    [details, show] = useState<unknown>();
  const path = (code: string) => "/business-units/" + encodeURIComponent(code);
  function clear() {
    setSnapshot(undefined);
    setReviews([]);
    show(undefined);
  }
  async function load(code: string, change?: Change, inspect?: string) {
    setBusy(true);
    setMessage("");
    setRetry(undefined);
    show(undefined);
    let pending = change;
    async function request(url: string, write?: Change) {
      const response = await fetch(base + url, {
        cache: "no-store",
        method: write?.method ?? "GET",
        headers: {
          Authorization: "Bearer " + token,
          ...(write?.body
            ? {
                "Content-Type": "application/json",
                "Idempotency-Key": write.key,
              }
            : {}),
        },
        body: write?.body,
      });
      if (response.status === 401 || response.status === 403)
        throw response.status;
      return response;
    }
    async function read(url: string) {
      const r = await request(url);
      if (!r.ok) throw Error();
      return r.json();
    }
    try {
      if (change) {
        const r = await request(change.url, change);
        if (r.status >= 500 && change.body) throw Error();
        pending = undefined;
        setMessage(
          r.ok
            ? change.body
              ? "Change saved."
              : "Refresh requested."
            : r.status === 409
              ? "Conflict. Check current values before trying again."
              : "Request rejected. Check the values and available sources.",
        );
        if (r.ok) select("stablePrice");
      }
      const grants: Access = await read("/unit-administration");
      setAccess(grants);
      if (code && !grants.units.includes(code)) {
        clear();
        setUnit("");
        setMessage("Unit access withdrawn.");
        return;
      }
      if (!code) return;
      const current = await read(path(code) + "/configuration");
      const items = await read(path(code) + "/source-reviews");
      if (inspect) show(await read(inspect));
      setSnapshot(current);
      setReviews(items);
    } catch (error) {
      clear();
      if (error === 401 || error === 403) {
        setAccess(undefined);
        setUnit("");
        setMessage(code || change ? "Administration access required." : "");
      } else {
        setRetry(pending);
        setMessage(
          pending
            ? "Change unconfirmed. Retry the same request."
            : "Could not load administration details.",
        );
      }
    } finally {
      setBusy(false);
    }
  }
  useEffect(() => {
    void load("");
  }, []);
  const save = (url: string, method: string, data?: object) =>
    void load(unit, {
      url,
      method,
      key: crypto.randomUUID(),
      body: data && JSON.stringify(data),
    });
  const config = snapshot?.config;
  if (!access && !message) return null;
  return (
    <section className="unit-admin">
      <h2>Unit administration</h2>
      {message && <p role="status">{message}</p>}
      <fieldset disabled={busy}>
        {retry && (
          <button onClick={() => void load(unit, retry)}>
            Retry unit change
          </button>
        )}
        <button onClick={() => void load(unit)}>Reload units</button>
        {access?.registration && (
          <form
            onSubmit={(e) => {
              e.preventDefault();
              save(
                "/unit-administration",
                "POST",
                Object.fromEntries(new FormData(e.currentTarget)),
              );
            }}
          >
            <h3>Register a unit</h3>
            <p>Registration grants no membership.</p>
            <label>
              Unique code
              <input
                required
                name="code"
                pattern="[a-z][a-z0-9\-]*"
                maxLength={48}
              />
            </label>
            <label>
              Unit name
              <input required name="name" />
            </label>
            <button>Register unit</button>
          </form>
        )}
        {!!access?.units.length && (
          <label>
            Administer unit
            <select
              value={unit}
              onChange={(e) => {
                clear();
                select("stablePrice");
                setUnit(e.target.value);
                void load(e.target.value);
              }}
            >
              <option value="">Choose a unit</option>
              {access.units.map((code) => (
                <option key={code}>{code}</option>
              ))}
            </select>
          </label>
        )}
        {snapshot && config && (
          <>
            <h3>{config.name}</h3>
            <p>
              ScanTrack {config.enabled ? "enabled" : "disabled"} · Logging{" "}
              {config.effectiveDetail}
            </p>
            {config.expires && <p>Logging window ends {config.expires}</p>}
            <details>
              <summary>Current settings and references</summary>
              <pre>
                {JSON.stringify(
                  {
                    settings: config.settings,
                    terms: config.terms,
                    names: config.names,
                    retired: config.retired,
                  },
                  null,
                  2,
                )}
              </pre>
            </details>
            <form
              onSubmit={(e) => {
                e.preventDefault();
                const fields: Record<string, unknown> = Object.fromEntries(
                  new FormData(e.currentTarget),
                );
                if (action === "stablePrice" || action === "materiality")
                  fields.value = Number(fields.value);
                save(path(unit) + "/configuration", "PATCH", {
                  action,
                  revision: snapshot.revision,
                  ...fields,
                });
                e.currentTarget.reset();
              }}
            >
              <label>
                Change
                <select
                  value={action}
                  onChange={(e) => select(e.target.value as Action)}
                >
                  {(Object.keys(actions) as Action[])
                    .filter((a) =>
                      a === "enable"
                        ? !config.enabled
                        : a === "disable" || a === "rotate"
                          ? config.enabled
                          : true,
                    )
                    .map((a) => (
                      <option key={a} value={a}>
                        {actions[a]}
                      </option>
                    ))}
                </select>
              </label>
              <UnitFields key={action} action={action} config={config} />
              <button>Save unit change</button>
            </form>
            <h3>Forecast and installation</h3>
            <button
              onClick={() => save(path(unit) + "/forecast-refresh", "POST")}
            >
              Request refresh
            </button>
            {Object.entries({
              "Refresh status": path(unit) + "/forecast-refresh",
              Versions: "/installation/versions",
              "Model routing": "/installation/model-routing",
            }).map(([label, url]) => (
              <button key={url} onClick={() => void load(unit, undefined, url)}>
                {label}
              </button>
            ))}
            {details !== undefined && (
              <pre>{JSON.stringify(details, null, 2)}</pre>
            )}
            <h3>Source reviews ({reviews.length})</h3>
            {reviews.map((item) => {
              const decide = (state: string, target?: string) =>
                save(path(unit) + "/source-reviews/" + item.resourceId, "PUT", {
                  state,
                  target,
                });
              return (
                <article key={item.resourceId}>
                  <strong>
                    {item.kind} · {item.state}
                  </strong>
                  <pre>{JSON.stringify(item.evidence, null, 2)}</pre>
                  {item.state === "flagged" ? (
                    <button onClick={() => decide("under_review")}>
                      Start review
                    </button>
                  ) : item.state === "under_review" ? (
                    <>
                      {item.evidence.confirmable && (
                        <button onClick={() => decide("resolved", "confirm")}>
                          Confirm extraction
                        </button>
                      )}
                      <form
                        onSubmit={(e) => {
                          e.preventDefault();
                          decide(
                            "resolved",
                            String(new FormData(e.currentTarget).get("target")),
                          );
                        }}
                      >
                        {item.kind === "extraction" ? (
                          <label>
                            Ingested signal reference
                            {item.evidence.currency &&
                              " or analyst note (note:0.50 in " +
                                item.evidence.currency +
                                "/unit)"}
                            <input name="target" required />
                          </label>
                        ) : (
                          <label>
                            Correction
                            <select required name="target">
                              {item.evidence.targets?.map((t) => (
                                <option key={t}>{t}</option>
                              ))}
                            </select>
                          </label>
                        )}
                        <button>Resolve</button>
                      </form>
                      <button onClick={() => decide("dismissed")}>
                        Dismiss
                      </button>
                    </>
                  ) : (
                    <pre>{JSON.stringify(item.decision, null, 2)}</pre>
                  )}
                </article>
              );
            })}
          </>
        )}
      </fieldset>
    </section>
  );
}
