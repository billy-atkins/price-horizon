import React, { useState } from "react";
import { createRoot } from "react-dom/client";
import { UserManager } from "oidc-client-ts";
import { SimulationView } from "./simulation-view";
import { Accuracy } from "./accuracy";
import {
  type AnswerView,
  consumeQuestion,
  choose,
  type Clarification,
  type Context,
} from "./session";
import { Administration, administrationSession } from "./administration";
import "./style.css";

async function connect() {
  const config = await (await fetch("/config.json")).json();
  const manager = new UserManager({
    authority: config.authority,
    client_id: "pricehorizon-web",
    response_type: "code",
    scope: "openid",
    redirect_uri: location.origin + "/",
    post_logout_redirect_uri: location.origin + "/",
  });
  if (new URL(location.href).searchParams.has("code")) {
    const signedIn = await manager.signinRedirectCallback();
    const saved = (signedIn.state as { answer?: string } | undefined)?.answer;
    history.replaceState(
      {},
      "",
      saved ? "/?answer=" + encodeURIComponent(saved) : "/",
    );
  }
  const user = await manager.getUser();
  const savedLink = new URL(location.href).searchParams.get("answer");
  const sessionKey = "pricehorizon-context:" + (user?.profile.sub ?? "");
  return { config, manager, user, savedLink, sessionKey };
}

// @app-spec specs/application/product/answer-engine/decision-context.md § Decision Context
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
// @app-spec specs/application/technical/identity-and-access.md § Business unit access, federated § Reopening a retained answer
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
function App({
  config,
  manager,
  user,
  savedLink,
  sessionKey,
}: Awaited<ReturnType<typeof connect>>) {
  const [saved, save] = useState<Context>(() =>
    JSON.parse(sessionStorage.getItem(sessionKey) ?? "{}"),
  );
  const [view, setView] = useState<AnswerView>();
  const [question, edit] = useState("");
  const [supplement, explain] = useState("");
  const [ephemeral, hold] = useState<Context>({});
  const [ask, clarify] = useState<Clarification>();
  const [error, showError] = useState("");
  const [busy, pending] = useState(false);
  const [units, setUnits] = useState<{ code: string; name: string }[]>([]);
  React.useEffect(() => {
    if (!user || user.expired) return;
    if (savedLink) {
      pending(true);
      fetch(
        config.query + "/delivered-answers/" + encodeURIComponent(savedLink),
        {
          headers: { Authorization: "Bearer " + user.access_token },
        },
      )
        .then((response) => consumeQuestion(response, setView))
        .catch((e) => showError(e.message))
        .finally(() => pending(false));
    }
    fetch(config.query + "/question-context", {
      headers: { Authorization: "Bearer " + user.access_token },
    })
      .then(async (r) => {
        if (!r.ok) throw Error("Could not load business units.");
        setUnits(await r.json());
      })
      .catch((e) => showError(e.message));
  }, []);
  function persist(value: Context) {
    save(value);
    sessionStorage.setItem(sessionKey, JSON.stringify(value));
  }
  async function send(context: Context) {
    pending(true);
    showError("");
    setView(undefined);
    history.replaceState({}, "", "/");
    clarify(undefined);
    try {
      const response = await fetch(config.query + "/questions", {
        method: "POST",
        headers: {
          Authorization: "Bearer " + user?.access_token,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question, ...context }),
      });
      clarify(
        await consumeQuestion(
          response,
          (next) => {
            setView(next);
            history.replaceState(
              {},
              "",
              "/?answer=" + encodeURIComponent(next.answer.resourceId),
            );
          },
          async (answer) => {
            const confirmation = await fetch(
              config.query +
                "/delivered-answers/" +
                encodeURIComponent(answer.resourceId) +
                "/receipt",
              {
                method: "POST",
                headers: {
                  Authorization: "Bearer " + user?.access_token,
                  "Content-Type": "application/json",
                },
                body: JSON.stringify({
                  questionId: answer.questionId,
                  unit: answer.unit,
                }),
              },
            );
            if (!confirmation.ok) throw Error("Confirmation unavailable");
          },
        ),
      );
    } catch (e) {
      showError(e instanceof Error ? e.message : "Question unavailable");
    } finally {
      pending(false);
    }
  }
  return (
    <main>
      <header>
        PriceHorizon{" "}
        <a className="admin-link" href="/administration">
          Administration
        </a>
      </header>
      <Accuracy
        query={config.query}
        token={user?.expired ? undefined : user?.access_token}
      />
      <h1>Ask a pricing question</h1>
      {!user || user.expired ? (
        <button
          onClick={() =>
            manager
              .signinRedirect({ state: { answer: savedLink } })
              .catch((e) => showError(e.message))
          }
        >
          Sign in
        </button>
      ) : (
        <>
          <section>
            <label>
              Business unit
              <select
                value={saved.unit ?? ""}
                onChange={(e) =>
                  persist({ ...saved, unit: e.target.value || undefined })
                }
              >
                <option value="">Choose later</option>
                {units.map((u) => (
                  <option key={u.code} value={u.code}>
                    {u.name}
                  </option>
                ))}
              </select>
            </label>
            <label>
              Kind of decision
              <select
                value={saved.decision ?? ""}
                onChange={(e) =>
                  persist({ ...saved, decision: e.target.value || undefined })
                }
              >
                <option value="">Choose later</option>
                <option>Strategic</option>
                <option>Tactical</option>
              </select>
            </label>
          </section>
          <form
            onSubmit={(e) => {
              e.preventDefault();
              hold({});
              explain("");
              void send(saved);
            }}
          >
            <label>
              Your question
              <textarea
                required
                value={question}
                onChange={(e) => {
                  edit(e.target.value);
                  clarify(undefined);
                }}
                disabled={busy}
              />
            </label>
            <button disabled={busy || !question.trim()}>Ask question</button>
          </form>
          {ask && (
            <section aria-live="polite">
              <h2>{ask.prompt}</h2>
              {ask.field === "entities" ? (
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    const next = {
                      ...ephemeral,
                      entityClarification: supplement,
                    };
                    hold(next);
                    void send({ ...saved, ...next });
                  }}
                >
                  <label>
                    Clarification
                    <input
                      required
                      value={supplement}
                      onChange={(e) => explain(e.target.value)}
                    />
                  </label>
                  <button disabled={busy || !supplement.trim()}>
                    Clarify question
                  </button>
                </form>
              ) : (
                ask.options.map((value) => (
                  <button
                    disabled={busy}
                    key={value}
                    onClick={() => {
                      const next = choose(saved, ask, value);
                      persist(next.saved);
                      void send({ ...ephemeral, ...next.request });
                    }}
                  >
                    {value}
                  </button>
                ))
              )}
            </section>
          )}
          {view && <AnswerPanel view={view} />}
          <button
            className="secondary"
            onClick={async () => {
              sessionStorage.removeItem(sessionKey);
              await manager.signoutRedirect();
            }}
          >
            Sign out
          </button>
        </>
      )}
      {error && <p role="alert">{error}</p>}
    </main>
  );
}

// @app-spec specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes
function originalWarning({ forecast }: AnswerView["answer"]) {
  const { lowConfidenceWarning, WarningThreshold } = forecast.rationale;
  if (typeof lowConfidenceWarning === "boolean") return lowConfidenceWarning;
  if (WarningThreshold == null || forecast.confidence == null) return undefined;
  // Both are fixed-point decimal fractions. Compare the digits at a common scale.
  const [scoreWhole, scorePart = ""] = forecast.confidence.split(".");
  const [limitWhole, limitPart = ""] = WarningThreshold.split(".");
  const scale = Math.max(scorePart.length, limitPart.length);
  return (
    BigInt(scoreWhole + scorePart.padEnd(scale, "0")) <
    BigInt(limitWhole + limitPart.padEnd(scale, "0"))
  );
}

// @app-spec specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § What a granularity drill-down shows
// @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
function MarketMap({ answer: a }: { answer: AnswerView["answer"] }) {
  const root = a.basis.market;
  const reports = [
    {
      market: root,
      forecast: a.forecast,
      source: a.source,
      reason: null,
      currency: a.currency,
    },
    ...(a.regions ?? []),
  ];
  const reported = new Set(reports.map((r) => r.market));
  const visited = new Set<string>();
  const parent = (name: string) => a.marketParents?.[name];
  function tile(region: (typeof reports)[number]): React.ReactNode {
    if (visited.has(region.market)) return null;
    visited.add(region.market);
    const children = reports.filter((r) => parent(r.market) === region.market);
    const price = region.forecast?.effectivePrice;
    return (
      <details
        open
        className="region"
        key={region.market}
        aria-label={region.market}
      >
        <summary>{region.market}</summary>
        <strong>
          {price != null
            ? `${region.currency} ${price} per unit`
            : region.reason}
        </strong>
        <p>
          {region.source} · {a.basis.metric}
        </p>
        {children.length > 0 && (
          <div className="region-grid">{children.map(tile)}</div>
        )}
      </details>
    );
  }
  const roots = reports.filter((r) => !reported.has(parent(r.market) ?? ""));
  const c = a.localComponents;
  return (
    <section aria-label="Market coverage">
      <h3>Market coverage · {a.basis.target}</h3>
      <p>
        Reported prices by region. Expand a market to inspect its figures and
        subregions.
      </p>
      <div className="market-map region-grid">
        {roots.map(tile)}
        {reports.map(tile)}
      </div>
      {a.requestedMarket && a.requestedMarket !== root && (
        <details className="local-market" open>
          <summary>{a.requestedMarket} · below reported coverage</summary>
          {a.localRate != null && c ? (
            <>
              <p>
                Local estimate · {a.currency} {a.localRate} per unit
              </p>
              <p>
                {a.currency} {c.Revenue} from {c.RevenueSource} divided by{" "}
                {c.Units} units from {c.UnitsSource}.
              </p>
            </>
          ) : (
            <>
              <p>
                Local estimate unavailable. Compatible local revenue and unit
                volume are unavailable for {a.requestedMarket}.
              </p>
              <p>
                Regional reference · {root} · {a.currency}{" "}
                {a.forecast.effectivePrice} per unit
              </p>
            </>
          )}
        </details>
      )}
    </section>
  );
}

// @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Zero contributions
// @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
function DriverExplanation({
  amount,
  evidence,
}: {
  amount: string;
  evidence: unknown;
}) {
  const d = evidence as {
    source?: string;
    modelVersion?: string;
    originalAmount?: string;
    signedEffect?: string;
    weight?: string;
    zeroReasons?: string[];
    effects?: {
      signal: { Reference: string; SourceCitation: string };
      originalAmount?: string;
      signedEffect: string;
    }[];
  };
  if (!/^-?0(\.0+)?$/.test(amount)) return null;
  return (
    <>
      {d.zeroReasons?.length ? (
        d.zeroReasons.map((reason) => <p key={reason}>{reason}</p>)
      ) : (
        <p>Zero contribution reason unavailable in this saved forecast.</p>
      )}
      <p>
        {d.source} {d.modelVersion} · Signed effect{" "}
        {d.signedEffect ?? "unavailable"} · Weight {d.weight ?? "unavailable"}
      </p>
      {d.originalAmount != null && <p>Original amount {d.originalAmount}</p>}
      {d.effects?.map(({ signal, originalAmount, signedEffect }, index) => (
        <p key={index}>
          {signal.Reference} · {signal.SourceCitation} · Original amount{" "}
          {originalAmount ?? "unavailable"} · Signed effect {signedEffect}
        </p>
      ))}
    </>
  );
}

// @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do § Zero contributions
// @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior
// @app-spec specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
// @app-spec specs/application/technical/predict-computation.md § Predict Computation § Driver Attribution
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
export function AnswerPanel({ view }: { view: AnswerView }) {
  const { answer: a, wire } = view;
  const f = a.forecast;
  const r = f.rationale;
  const own = a.price?.observation;
  const warning = originalWarning(a);
  const rows = [
    { label: a.competitor, price: f.effectivePrice, reason: null },
    ...a.candidates.map((c) => ({
      label: c.displayLabel,
      price: c.effectivePrice.value,
      reason: c.effectivePrice.reason,
    })),
  ];
  const max = Math.max(...rows.map((row) => Number(row.price))) || 1;
  return (
    <article aria-label="Delivered answer">
      <div className="answer-heading">
        <span>
          {a.unit} · {a.decisionType}
        </span>
        <a href={`?answer=${a.resourceId}`}>Saved answer link</a>
      </div>
      <h2>{a.submittedQuestion || "Original question wording unavailable."}</h2>
      <p>
        {!a.requestedMarket
          ? "Original requested market unknown"
          : a.requestedMarket === a.basis.market
            ? a.basis.market
            : `${a.requestedMarket} · grounded in ${a.basis.market}`}{" "}
        · {a.basis.metric}
      </p>
      <section aria-label="Forecast scorecard" className="scorecard">
        <div>
          <span>
            {a.competitor} · {a.basis.target}
          </span>
          <strong>
            {a.currency} {f.effectivePrice}
          </strong>
        </div>
        <div>
          <span>Forecast range</span>
          <strong>
            {f.lower} – {f.upper}
          </strong>
        </div>
        <div>
          <span>Confidence</span>
          <strong>{f.confidence ?? "Original score unavailable"}</strong>
        </div>
      </section>
      {warning === undefined && (
        <p role="status">
          Warning assessment unavailable.{" "}
          {f.confidence == null
            ? r.WarningThreshold == null
              ? "The original score and threshold are missing."
              : "The original score is missing."
            : "The original threshold is missing."}
        </p>
      )}
      {warning === false && (
        <p>Recorded assessment · no low-confidence warning.</p>
      )}
      {warning && (
        <p role="status">Low confidence. Inspect the evidence before acting.</p>
      )}
      <p>
        Origin {a.basis.origin} · Target window {a.basis.windowStart} to{" "}
        {a.basis.windowEnd} (exclusive)
      </p>
      <p data-testid="narrative">
        {a.renderedNarrative || "Original narrative unavailable."}
      </p>
      <MarketMap answer={a} />
      <section aria-label="Price comparison">
        <h3>Price comparison · {a.currency}</h3>
        <p>
          {a.brand} ·{" "}
          {own
            ? `${a.currency} ${own.effectivePrice} on ${own.origin} · ${own.source}`
            : (a.price?.unavailableReason ??
              "Original Brand A price evidence unavailable.")}
        </p>
        {rows.map(({ label, price, reason }, i) => (
          <div className="comparison" key={i}>
            <span>{label}</span>
            <span className="track" aria-hidden="true">
              {price != null && (
                <span style={{ width: `${(100 * Number(price)) / max}%` }} />
              )}
            </span>
            <strong>{price ?? reason}</strong>
          </div>
        ))}
      </section>
      <section aria-label="Forecast rationale">
        <h3>Forecast rationale</h3>
        <p>
          Starting price {a.currency} {f.startingPrice} · {f.direction}
        </p>
        <p>
          {r.sourceCredibilityReason}. {r.triangulationReason}.
        </p>
        <h4>Driver breakdown</h4>
        {Object.entries(r.contributions).map(([driver, amount]) => (
          <details key={driver}>
            <summary>
              {driver} · {amount}
            </summary>
            <DriverExplanation
              amount={amount}
              evidence={r.driverEvidence[driver]}
            />
            <pre>{JSON.stringify(r.driverEvidence[driver], null, 2)}</pre>
          </details>
        ))}
        <details>
          <summary>Forecast evidence and versions</summary>
          <pre>
            {JSON.stringify(
              { rationale: r, provenance: a.provenance },
              null,
              2,
            )}
          </pre>
        </details>
      </section>
      {a.candidates.length > 0 && <SimulationView json={wire} />}
    </article>
  );
}
if (typeof document !== "undefined") {
  const root = createRoot(document.getElementById("root")!);
  if (location.pathname === "/administration") {
    root.render(<Administration {...await administrationSession()} />);
  } else {
    root.render(<App {...await connect()} />);
  }
}
