import React, { useState } from "react";
import { createRoot } from "react-dom/client";
import { UserManager } from "oidc-client-ts";
import { choose, type Clarification, type Context } from "./session";
import "./style.css";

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
  await manager.signinRedirectCallback();
  history.replaceState({}, "", "/");
}
const user = await manager.getUser();
const sessionKey = "pricehorizon-context:" + (user?.profile.sub ?? "");

// @app-spec specs/application/product/answer-engine/decision-context.md § Decision Context
function App() {
  const [saved, save] = useState<Context>(() =>
    JSON.parse(sessionStorage.getItem(sessionKey) ?? "{}"),
  );
  const [question, edit] = useState("");
  const [supplement, explain] = useState("");
  const [ephemeral, hold] = useState<Context>({});
  const [ask, clarify] = useState<Clarification>();
  const [error, showError] = useState("");
  const [busy, pending] = useState(false);
  const [units, setUnits] = useState<{ code: string; name: string }[]>([]);
  React.useEffect(() => {
    if (!user || user.expired) return;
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
      const result = await response.json();
      if (!response.ok) throw Error(result.detail ?? "Question unavailable");
      clarify(result);
    } catch (e) {
      showError(e instanceof Error ? e.message : "Question unavailable");
    } finally {
      pending(false);
    }
  }
  return (
    <main>
      <header>PriceHorizon</header>
      <h1>Ask a pricing question</h1>
      {!user || user.expired ? (
        <button
          onClick={() =>
            manager.signinRedirect().catch((e) => showError(e.message))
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
createRoot(document.getElementById("root")!).render(<App />);
