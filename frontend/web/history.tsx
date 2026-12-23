import React, { useEffect, useRef, useState } from "react";

type Entry = {
  id: string;
  unit?: string;
  at: string;
  actor: string;
  action: string;
  outcome: string;
  deliveryId?: string;
  receivedAt?: string;
  setting?: string;
};
type Results = {
  data: Entry[];
  daily: { day: string; count: number }[];
  retention: { months: number; cutoff?: string };
  snapshot: string;
  links: { next: string | null };
};
const fields = {
  unit: "Audit unit code (leave blank for identity history)",
  actor: "Actor subject",
  action: "Action",
  setting: "Setting",
  from: "From (UTC, inclusive)",
  to: "Until (UTC, exclusive)",
  competitor: "Competitor",
  geography: "Requested geography",
  wording: "Words in delivered answer",
};

// @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility
// @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Reviewing audit activity
// @app-spec specs/application/product/tenant-administration/audit-log-visibility.md § Audit Log Visibility § Values in the change history
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Audit readers
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Collections
export function History({ base, token }: { base: string; token: string }) {
  const [result, setResult] = useState<Results>();
  const [detail, setDetail] = useState<Entry>();
  const [message, setMessage] = useState("");
  const query = useRef("");
  const active = useRef<AbortController | null>(null);
  function reset() {
    active.current?.abort();
    setResult(undefined);
    setDetail(undefined);
    setMessage("");
  }
  useEffect(() => {
    reset();
    return () => active.current?.abort();
  }, [base, token]);
  async function read(
    kind: "search" | "page" | "detail" | "export",
    id?: string,
  ) {
    active.current?.abort();
    const controller = new AbortController();
    active.current = controller;
    setMessage("Loading history…");
    setDetail(undefined);
    const filters = new URLSearchParams(query.current);
    if (result && (kind === "detail" || kind === "export"))
      filters.set("snapshot", result.snapshot);
    const path =
      kind === "page"
        ? result!.links.next!
        : base +
          "/history" +
          (kind === "detail" ? "/" + id : kind === "export" ? "/export" : "") +
          "?" +
          filters;
    try {
      const url = new URL(path, location.href);
      if (url.origin !== new URL(base, location.href).origin) throw new Error();
      const response = await fetch(url, {
        headers: { Authorization: "Bearer " + token },
        signal: controller.signal,
        redirect: "error",
        cache: "no-store",
      });
      if (controller.signal.aborted) return;
      if (!response.ok) {
        setResult(undefined);
        setMessage(
          response.status === 410
            ? "History changed or expired. Search again."
            : response.status === 403
              ? "Access denied. Check your business unit and role."
              : "History unavailable. Check the filters and retry.",
        );
        return;
      }
      if (kind === "export") {
        const blob = await response.blob();
        if (controller.signal.aborted) return;
        const link = document.createElement("a");
        link.href = URL.createObjectURL(blob);
        link.download = "history.json";
        link.click();
        setTimeout(() => URL.revokeObjectURL(link.href), 1000);
      } else {
        const value = await response.json();
        if (controller.signal.aborted) return;
        if (kind === "detail") setDetail(value);
        else setResult(value);
      }
      setMessage("");
    } catch {
      if (!controller.signal.aborted) {
        setResult(undefined);
        setMessage("History unavailable. Try again.");
      }
    }
  }
  return (
    <section aria-label="Audit history">
      <h2>Audit history</h2>
      <p>
        Search the last 30 days or select a UTC date range. Unit searches
        include installation activity.
      </p>
      <form
        onChange={reset}
        onSubmit={(event) => {
          event.preventDefault();
          reset();
          const params = new URLSearchParams();
          new FormData(event.currentTarget).forEach((value, key) => {
            if (value) params.set(key, String(value));
          });
          query.current = params.toString();
          void read("search");
        }}
      >
        {Object.entries(fields).map(([name, label]) => (
          <label key={name}>
            {label}
            <input
              type={name === "from" || name === "to" ? "date" : "text"}
              name={name}
            />
          </label>
        ))}
        <button>Search history</button>
      </form>
      <p role="status">{message}</p>
      {result && (
        <>
          <p>
            Retention is {result.retention.months} months.{" "}
            {result.retention.cutoff
              ? "Earlier activity may be missing before " +
                result.retention.cutoff
              : "No deletion cutoff recorded."}
          </p>
          {result.data.length === 0 ? (
            <p>No matching activity.</p>
          ) : (
            <>
              <p>
                {result.daily
                  .map((d) => d.day + " (" + d.count + ")")
                  .join(" · ")}
              </p>
              <button onClick={() => void read("export")}>
                Export all matches without answer content
              </button>
              <ol>
                {result.data.map((e) => (
                  <li key={e.id}>
                    <button onClick={() => void read("detail", e.id)}>
                      {e.at} ·{" "}
                      {e.unit ??
                        (e.action === "question_asked"
                          ? "Unresolved"
                          : "Installation")}{" "}
                      · {e.actor} · {e.action} {e.setting} · {e.outcome}
                    </button>
                  </li>
                ))}
              </ol>
              {result.links.next && (
                <button onClick={() => void read("page")}>Next page</button>
              )}
              {detail && (
                <article>
                  <h3>Event details</h3>
                  {detail.deliveryId && (
                    <p>
                      {detail.receivedAt
                        ? "Receipt confirmed at " + detail.receivedAt
                        : "Receipt unconfirmed"}
                    </p>
                  )}
                  <pre
                    style={{ whiteSpace: "pre-wrap", overflowWrap: "anywhere" }}
                  >
                    {JSON.stringify(detail, null, 2)}
                  </pre>
                  <button onClick={() => setDetail(undefined)}>
                    Close details
                  </button>
                </article>
              )}
            </>
          )}
        </>
      )}
    </section>
  );
}
