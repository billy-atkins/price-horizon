import React from "react";

interface Amount {
  value: string | null;
  reason?: string | null;
}
interface Operand {
  name: string;
  value: string | null;
  unit: string;
  source: string;
  start: string;
  end: string;
}
interface Projection extends Amount {
  unit: string;
  calculation: string;
  inputs: Operand[];
}
interface Candidate {
  candidateId: string;
  displayLabel: string;
  tradeOff: string;
  currency: string;
  effectivePrice: Amount;
  priceGap: Amount;
  relativePriceIndex: Amount;
}
interface ModelCall {
  model: string;
  declaration: { version: string };
  inputs: string;
  outputs: string;
}
interface Outcome {
  candidateId: string;
  source: string;
  vintage: string;
  metrics: Record<string, Projection>;
  calls: ModelCall[];
}
interface Confidence {
  score: string | null;
  parentScore: string | null;
  modelConfidence: string | null;
  modelFreshness: string | null;
  evidence: Record<
    string,
    {
      lower: string | null;
      upper: string | null;
      unit: string;
      referenceWidth: string | null;
      referenceUnit: string;
      calibration: string | null;
      validated: string | null;
    }
  >;
  capped: boolean;
  limitingConfidence: string[];
  limitingFreshness: string[];
  scoringDate: string | null;
  inputIssues?: { name: string; version: string; reason: string }[];
  unavailableReasons?: string[];
  issues: Record<string, string>;
}
interface SimulationViewData {
  basis?: { market: string; windowStart: string; windowEnd: string };
  requestedMarket?: string;
  localMeasures?:
    | {
        candidateId: string;
        metric: string;
        market: string;
        unit: string;
        estimate: string | null;
        reason: string | null;
        parentSource: string | null;
        evidence: unknown;
      }[]
    | null;
  candidates: Candidate[];
  groups?: { memberIds: string[] }[] | null;
  simulation?: { outcomes: Outcome[]; confidence: Confidence } | null;
  simulationFailure?: string | null;
  groupingFailure?: string | null;
}
const names: Record<string, string> = {
  share: "Volume share",
  volume: "Brand volume",
  margin: "Margin",
  category_units: "Category volume",
  category_growth: "Category growth",
  revenue: "Revenue",
};
function amount(a: Amount, unit: string) {
  return a.value == null
    ? (a.reason ?? "Unavailable")
    : `${a.value} ${unit}`.trim();
}

// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Option Consolidation
function readSimulation(json: string): SimulationViewData {
  const exact = JSON as typeof JSON & {
    rawJSON(source: string): { rawJSON: string };
    isRawJSON(value: unknown): value is { rawJSON: string };
  };
  // Keep the wire digits until the evidence has been formatted. Converting to a
  // JavaScript number first would make distinct decimal prices compare equal.
  const document = JSON.parse(
    json,
    (_key, value, context?: { source: string }) => {
      if (typeof value !== "number") return value;
      if (!context)
        throw new Error("The browser cannot read exact simulation values.");
      return exact.rawJSON(context.source);
    },
  );
  for (const outcome of document.simulation?.outcomes ?? []) {
    for (const call of outcome.calls) {
      call.inputs = JSON.stringify(call.inputs, null, 2);
      call.outputs = JSON.stringify(call.outputs, null, 2);
    }
  }
  // System.Decimal financial measures are serialized in fixed-point notation.
  // Scale does not distinguish prices; preserve all significant digits.
  return JSON.parse(
    JSON.stringify(document, (_key, value) =>
      exact.isRawJSON(value)
        ? value.rawJSON.replace(/(\.\d*?[1-9])0+$|\.0+$/, "$1")
        : value,
    ),
  );
}

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Simulated Outcome
function contributingCalls(outcome: Outcome, field: string) {
  const sources = new Set<string>();
  const visited = new Set<string>();
  function visit(name: string) {
    const projection = outcome.metrics[name];
    if (!projection || visited.has(name)) return;
    visited.add(name);
    sources.add(projection.calculation);
    for (const input of projection.inputs) {
      if (outcome.metrics[input.name]?.calculation === input.source)
        visit(input.name);
    }
  }
  visit(field);
  return outcome.calls.filter((call) =>
    sources.has(call.model + "/" + call.declaration.version),
  );
}
// @app-spec specs/application/product/answer-engine/drill-down.md § Drill-down: cross-cutting, available at every stage § What a granularity drill-down shows
// @app-spec specs/application/product/answer-engine/simulate.md § Simulate: what follows for the business
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Simulated Outcome
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Confidence and rationale package, extended
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
export function SimulationView({ json }: { json: string }) {
  const result = React.useMemo(() => readSimulation(json), [json]);
  const [metric, setMetric] = React.useState("price");
  const basis = result.basis;
  const belowGrid =
    result.requestedMarket && result.requestedMarket !== basis?.market;
  const candidates = new Map(result.candidates.map((c) => [c.candidateId, c]));
  const outcomes = new Map(
    result.simulation?.outcomes.map((o) => [o.candidateId, o]),
  );
  const groups =
    result.groups ??
    result.candidates.map((c) => ({ memberIds: [c.candidateId] }));
  const confidence = result.simulation?.confidence;
  const comparison = [
    ["price", "Effective price"],
    ["gap", "Price gap"],
    ["index", "Relative price index"],
    ...Object.entries(names),
  ].map(([field, label]) => {
    const values = groups.map((group) =>
      group.memberIds.map((id) => {
        const candidate = candidates.get(id)!;
        if (field === "price")
          return amount(candidate.effectivePrice, candidate.currency);
        if (field === "gap")
          return amount(candidate.priceGap, candidate.currency);
        if (field === "index") return amount(candidate.relativePriceIndex, "");
        const projection = outcomes.get(id)?.metrics[field];
        return projection ? amount(projection, projection.unit) : "Unavailable";
      }),
    );
    return { label, values };
  });
  const equalChoices =
    result.groups?.length === 2 &&
    result.candidates.every(
      (candidate) =>
        candidate.effectivePrice.value != null &&
        candidate.priceGap.value != null &&
        candidate.relativePriceIndex.value != null &&
        Object.keys(names).every(
          (field) =>
            outcomes.get(candidate.candidateId)?.metrics[field]?.value != null,
        ),
    ) &&
    comparison.every((row) => new Set(row.values.flat()).size === 1);
  return (
    <section aria-label="Pricing options">
      <h2>Pricing options</h2>
      {basis && (
        <p>
          Options for {basis.market} · {basis.windowStart} to {basis.windowEnd}
        </p>
      )}
      <fieldset>
        <legend>Inspect a saved measure</legend>
        {["price", "volume", "margin", "share"].map((key) => (
          <button
            type="button"
            aria-pressed={metric === key}
            key={key}
            onClick={() => setMetric(key)}
          >
            {key[0].toUpperCase() + key.slice(1)}
          </button>
        ))}
      </fieldset>
      <section aria-label="Selected measure" aria-live="polite">
        {metric !== "price" && (
          <p>
            No attribution was computed for this measure. The original price
            explanation remains under Forecast rationale.
          </p>
        )}
        {result.candidates.map((candidate) => {
          const id = candidate.candidateId;
          const projection = outcomes.get(id)?.metrics[metric];
          const local = result.localMeasures?.find(
            (row) => row.candidateId === id && row.metric === metric,
          );
          return (
            <div key={id}>
              <strong>
                {candidate.displayLabel} · {id}
              </strong>
              <p>
                {belowGrid &&
                  projection?.value != null &&
                  metric !== "volume" &&
                  projection.unit !== candidate.currency &&
                  "Regional reference · "}
                {basis?.market} ·{" "}
                {metric === "price"
                  ? amount(
                      candidate.effectivePrice,
                      candidate.currency + "/unit",
                    )
                  : projection
                    ? amount(projection, projection.unit)
                    : (candidate.effectivePrice.reason ??
                      result.simulationFailure ??
                      "Measure unavailable. A new calculation requires a new question.")}{" "}
                {projection?.value != null && <>· {projection.calculation}</>}
              </p>
              {belowGrid &&
                metric !== "price" &&
                (local ? (
                  <>
                    <p>
                      {local.market} ·{" "}
                      {local.estimate != null
                        ? "Local estimate · " +
                          local.estimate +
                          " " +
                          local.unit
                        : "Local estimate unavailable. " + local.reason}
                    </p>
                    {local.evidence != null && (
                      <details>
                        <summary>
                          Local basis · {id} · {metric}
                        </summary>
                        <p>
                          Regional source ·{" "}
                          {local.parentSource ?? "Unavailable"}
                        </p>
                        <pre>{JSON.stringify(local.evidence, null, 2)}</pre>
                      </details>
                    )}
                  </>
                ) : (
                  <p>
                    Local {metric} unavailable. No local evidence was retained
                    for this option.
                  </p>
                ))}
            </div>
          );
        })}
      </section>
      {result.simulationFailure && <p>{result.simulationFailure}</p>}
      {result.groupingFailure && <p>{result.groupingFailure}</p>}
      {result.simulation && (
        <table>
          <caption>Projected outcomes by pricing option</caption>
          <thead>
            <tr>
              <th scope="col">Measure</th>
              {groups.map((group) => (
                <th key={group.memberIds[0]} scope="col">
                  {group.memberIds
                    .map((id) => candidates.get(id)!.displayLabel)
                    .join(" / ")}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {comparison.map(({ label, values }) => (
              <tr key={label}>
                <th scope="row">{label}</th>
                {values.map((entries, index) => (
                  <td key={groups[index].memberIds[0]}>
                    {new Set(entries).size === 1
                      ? entries[0]
                      : "Varies by member"}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      )}
      {equalChoices && <p>Both choices have equal projected results.</p>}
      {groups.map((group) => (
        <details key={JSON.stringify(group.memberIds)}>
          <summary>
            {group.memberIds
              .map((id) => candidates.get(id)!.displayLabel)
              .join(" / ")}
          </summary>
          {group.memberIds.map((id) => {
            const candidate = candidates.get(id)!;
            const outcome = outcomes.get(id);
            return (
              <details key={id}>
                <summary>
                  {candidate.displayLabel} ({id})
                </summary>
                <p>{candidate.tradeOff}</p>
                <dl>
                  <dt>Effective price</dt>
                  <dd>
                    {amount(candidate.effectivePrice, candidate.currency)}
                  </dd>
                  <dt>Price gap</dt>
                  <dd>{amount(candidate.priceGap, candidate.currency)}</dd>
                  <dt>Relative price index</dt>
                  <dd>{amount(candidate.relativePriceIndex, "")}</dd>
                </dl>
                {outcome && (
                  <>
                    <p>
                      Snapshot {outcome.vintage} · {outcome.source}
                    </p>
                    <p>
                      {outcome.metrics.revenue.value != null
                        ? `At ${amount(candidate.effectivePrice, candidate.currency)} per unit, the volume model projects ${amount(outcome.metrics.volume, "units")}, yielding ${amount(outcome.metrics.revenue, candidate.currency)} in revenue.`
                        : `Revenue is unavailable. ${outcome.metrics.revenue.reason ?? ""}`}{" "}
                      {outcome.metrics.category_units.value != null
                        ? `The volume-share model assigns this option a fraction of ${outcome.metrics.share.value} of projected category volume.`
                        : outcome.metrics.category_units.reason}
                    </p>
                    {Object.entries(outcome.metrics).map(([field, metric]) => (
                      <details key={field}>
                        <summary>
                          {names[field] ?? field} ·{" "}
                          {amount(metric, metric.unit)}
                        </summary>
                        <p>{metric.calculation}</p>
                        <ul>
                          {metric.inputs.map((input) => (
                            <li key={input.name}>
                              {input.name} · {input.value ?? "Unavailable"}{" "}
                              {input.unit} · {input.start} to {input.end} ·{" "}
                              {input.source}
                            </li>
                          ))}
                        </ul>
                        {contributingCalls(outcome, field).map((call) => (
                          <div key={call.model}>
                            <h4>
                              {call.model}/{call.declaration.version}
                            </h4>
                            <h4>Model inputs</h4>
                            <pre>{call.inputs}</pre>
                            <h4>Model outputs</h4>
                            <pre>{call.outputs}</pre>
                          </div>
                        ))}
                      </details>
                    ))}
                  </>
                )}
                {confidence && (
                  <details>
                    <summary>
                      Simulation confidence ·{" "}
                      {confidence.score ?? "Unavailable"}
                    </summary>
                    <p>
                      Scoring date · {confidence.scoringDate ?? "Unavailable"}
                    </p>
                    {confidence.score != null && (
                      <>
                        <p>
                          Limiting model confidence ·{" "}
                          {confidence.limitingConfidence.join(", ")}
                        </p>
                        <p>
                          Limiting freshness ·{" "}
                          {confidence.limitingFreshness.join(", ")}
                        </p>
                        <p>
                          Model confidence {confidence.modelConfidence} · Model
                          freshness {confidence.modelFreshness}
                        </p>
                        <p>
                          {confidence.capped
                            ? "Capped by forecast confidence"
                            : "Forecast confidence ceiling"}{" "}
                          · {confidence.parentScore}
                        </p>
                      </>
                    )}
                    {Object.entries(confidence.evidence).map(
                      ([id, version]) => (
                        <details key={id}>
                          <summary>{id} calibration evidence</summary>
                          <p>
                            Interval {version.lower ?? "Unknown"} to{" "}
                            {version.upper ?? "Unknown"} {version.unit}
                          </p>
                          <p>
                            Reference width{" "}
                            {version.referenceWidth ?? "Unknown"}{" "}
                            {version.referenceUnit} ·{" "}
                            {version.calibration ?? "Unknown calibration"}
                          </p>
                          <p>Last validated {version.validated ?? "Unknown"}</p>
                        </details>
                      ),
                    )}
                    {confidence.unavailableReasons?.map((reason) => (
                      <p key={reason}>{reason}</p>
                    ))}
                    {confidence.inputIssues
                      ? confidence.inputIssues.map(
                          ({ name, version, reason }) => (
                            <p key={name + "/" + version + reason}>
                              {name}/{version} · {reason}
                            </p>
                          ),
                        )
                      : Object.entries(confidence.issues).map(
                          ([model, issue]) => (
                            <p key={model}>
                              {model} · {issue}
                            </p>
                          ),
                        )}
                  </details>
                )}
              </details>
            );
          })}
        </details>
      ))}
    </section>
  );
}
