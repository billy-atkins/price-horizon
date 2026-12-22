import React, { useState, useRef } from "react";

// @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report
type Coverage = {
  total: number;
  earlier: number;
  certified: number;
  coveredFrom: string;
  until: string;
  complete: boolean;
};
type Delivery = {
  issuer: string;
  subject: string;
  delivery: string;
  asked: string;
  confirmed: boolean;
  answer: { submittedQuestion: string; renderedNarrative: string };
};
type Row = {
  forecastId: string;
  businessUnit: string;
  competitor: string;
  brand: string;
  market: string;
  origin: string;
  start: string | null;
  end: string | null;
  currency: string;
  vintage: string;
  state: string;
  verdict: string | null;
  reason: string | null;
  signedError: number | null;
  cutoff: string | null;
  evidence: unknown;
  outcome: unknown;
  deliveries: Coverage;
  receipts: Coverage;
  details: Delivery[] | null;
};
type Page = {
  data: Row[];
  links: { next: string | null };
  snapshot: string;
  from: string;
  until: string;
  scored: number;
};

// @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy
// @app-spec specs/application/product/platform-and-compliance-operations/onboarding-verification.md § Onboarding Verification
export function coverageText(c: Coverage) {
  const range =
    c.coveredFrom === c.until
      ? "No certified interval"
      : c.coveredFrom + " to " + c.until + " (exclusive)";
  return [
    c.complete ? "Complete" : "Incomplete count · retained only",
    range,
    c.certified + " certified",
    c.earlier + " earlier retained",
    !c.complete && c.total === 0 ? "Zero does not establish no activity." : "",
  ]
    .filter(Boolean)
    .join(" · ");
}

// @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy
// @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility
function Evidence({ row: r }: { row: Row }) {
  return (
    <article>
      <h3>
        {r.businessUnit} · {r.competitor} / {r.brand} · {r.market}
      </h3>
      <p>
        {r.origin} · {r.start ?? "Unknown start"} to {r.end ?? "unknown end"}{" "}
        (exclusive) · {r.vintage}
      </p>
      <p>
        <strong>{r.verdict ?? r.state}</strong> {r.reason} · Signed error{" "}
        {r.signedError === null ? "unknown" : r.signedError + " " + r.currency}{" "}
        {r.cutoff && "as of " + r.cutoff}
      </p>
      <p>
        <strong>{r.deliveries.total} prepared</strong> ·{" "}
        {coverageText(r.deliveries)}
      </p>
      <p>
        <strong>{r.receipts.total} confirmed</strong> ·{" "}
        {coverageText(r.receipts)}
      </p>
      <details>
        <summary>Forecast evidence and actuals</summary>
        <pre>
          {JSON.stringify(
            {
              forecast: r.forecastId,
              evidence: r.evidence,
              outcome: r.outcome,
            },
            null,
            2,
          )}
        </pre>
      </details>
      {r.details?.map((d) => (
        <details key={d.delivery}>
          <summary>
            {d.asked} · {d.issuer} / {d.subject} · {d.answer.submittedQuestion}{" "}
            · {d.confirmed ? "Confirmed" : "Unconfirmed"}
          </summary>
          <p>{d.answer.renderedNarrative}</p>
          <pre>{JSON.stringify(d.answer, null, 2)}</pre>
        </details>
      ))}
    </article>
  );
}

// @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy § Continuing a report
// @app-spec specs/application/technical/query-service/evidence-and-accuracy-reporting.md § Bulk Evidence and Accuracy Report § Who sees which business units
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
export function Accuracy({ query, token }: { query: string; token?: string }) {
  const [page, setPage] = useState<Page>();
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const form = useRef<HTMLFormElement>(null);
  const active = useRef<AbortController | null>(null);
  function clearReport() {
    active.current?.abort();
    active.current = null;
    setPage(undefined);
    setError("");
    setBusy(false);
  }
  React.useEffect(() => {
    clearReport();
    return () => active.current?.abort();
  }, [query, token]);
  async function open(next?: string) {
    const fields = new FormData(form.current!);
    const support = String(fields.get("support") ?? "").trim();
    clearReport();
    const controller = new AbortController();
    active.current = controller;
    setBusy(true);
    try {
      const url = new URL(next ?? query + "/accuracy-reports");
      if (url.origin !== new URL(query).origin) throw new Error();
      if (!next)
        for (const key of ["businessUnit", "from", "until", "limit"]) {
          const value = String(fields.get(key) ?? "").trim();
          if (value) url.searchParams.set(key, value);
        }
      if (!support && !token) {
        setError("Sign in or enter a Platform session token.");
        return;
      }
      const response = await fetch(url, {
        signal: controller.signal,
        headers: { Authorization: "Bearer " + (support || token) },
        redirect: "error",
        cache: "no-store",
      });
      if (controller.signal.aborted) return;
      if (!response.ok) {
        const problem = await response.json();
        if (controller.signal.aborted) return;
        const messages = new Map([
          ["forbidden", "Report access denied."],
          [
            "collection-scope-changed",
            "Access changed. Open a new report with your current permissions.",
          ],
          [
            "snapshot-unavailable",
            "The original report is no longer available. Open a new report with retained records.",
          ],
          [
            "invalid-request",
            next
              ? "Invalid next-page link. Open a new report."
              : "Check the report dates, unit and page size.",
          ],
        ]);
        setError(
          messages.get(problem.code) ??
            "Report unavailable. Check your session and try again.",
        );
        return;
      }
      const result = await response.json();
      if (!controller.signal.aborted) setPage(result);
    } catch {
      if (!controller.signal.aborted)
        setError("Report unavailable. Try again.");
    } finally {
      if (!controller.signal.aborted) setBusy(false);
    }
  }
  return (
    <details
      onToggle={(e) => {
        if (!e.currentTarget.open) {
          clearReport();
          form.current?.reset();
        }
      }}
    >
      <summary>Forecast accuracy</summary>
      <form
        ref={form}
        onChange={clearReport}
        onSubmit={(e) => {
          e.preventDefault();
          void open();
        }}
      >
        <fieldset disabled={busy}>
          <legend>Report scope</legend>
          <label>
            Business unit code
            <input name="businessUnit" placeholder="demo-unit" />
          </label>
          <label>
            Platform session token (optional)
            <input type="password" name="support" autoComplete="off" />
          </label>
          <p>
            Unit administrators select one unit. Platform operators can leave
            the unit blank to review the installation.
          </p>
          <label>
            Question dates from (UTC)
            <input name="from" type="date" />
          </label>
          <label>
            Until (exclusive, UTC)
            <input name="until" type="date" />
          </label>
          <label>
            Rows per page
            <input
              name="limit"
              type="number"
              min="1"
              max="100"
              defaultValue="50"
            />
          </label>
          <button>Open report</button>
        </fieldset>
      </form>
      {busy && <p role="status">Reading forecast evidence…</p>}
      {error && <p role="alert">{error}</p>}
      {page && (
        <section>
          <h2>{page.scored} scored forecasts</h2>
          <p>
            Opened {page.snapshot}. Question activity from {page.from} to{" "}
            {page.until} (exclusive).
          </p>
          {!page.data.length && <p>No matching forecasts.</p>}
          {page.data.map((r) => (
            <Evidence key={r.forecastId} row={r} />
          ))}
          {page.links.next && (
            <button onClick={() => void open(page.links.next!)}>
              Next page
            </button>
          )}
        </section>
      )}
    </details>
  );
}
