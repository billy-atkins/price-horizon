export type Context = {
  unit?: string;
  decision?: string;
  questionDecision?: string;
  entityClarification?: string;
};
export type Clarification = {
  field: "unit" | "decision" | "entities";
  lifetime: "session" | "question";
  prompt: string;
  options: string[];
};

// @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Session context
export function choose(
  saved: Context,
  ask: Clarification,
  value: string,
): { saved: Context; request: Context } {
  if (ask.field === "entities")
    return { saved, request: { ...saved, entityClarification: value } };
  if (ask.field === "decision" && ask.lifetime === "question")
    return { saved, request: { ...saved, questionDecision: value } };
  const next = { ...saved, [ask.field]: value };
  return { saved: next, request: next };
}

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
export interface DeliveredAnswer {
  code: "answer";
  resourceId: string;
  questionId: string;
  submittedQuestion?: string | null; // Older deliveries may lack the original wording.
  unit: string;
  brand: string;
  competitor: string;
  requestedMarket?: string;
  marketParents?: Record<string, string>;
  regions?: {
    market: string;
    source: string;
    currency: string | null;
    reason: string | null;
    forecast: { effectivePrice: string } | null;
  }[];
  localRate?: string | null;
  localComponents?: {
    Revenue: string;
    Units: string;
    RevenueSource: string;
    UnitsSource: string;
  } | null;
  decisionType: string;
  source: string;
  currency: string;
  basis: {
    origin: string;
    target: string;
    market: string;
    windowStart: string;
    windowEnd: string;
    metric: string;
  };
  price?: {
    observation: {
      effectivePrice: string;
      origin: string;
      source: string;
    } | null;
    unavailableReason: string | null;
  };
  forecast: {
    startingPrice: string;
    effectivePrice: string;
    lower: string;
    upper: string;
    confidence?: string;
    direction: string;
    rationale: {
      contributions: Record<string, string>;
      driverEvidence: Record<string, unknown>;
      lowConfidenceWarning?: boolean;
      WarningThreshold?: string;
      sourceCredibilityReason: string;
      triangulationReason: string;
    };
  };
  candidates: {
    candidateId: string;
    displayLabel: string;
    effectivePrice: { value: string | null; reason: string | null };
  }[];
  renderedNarrative?: string;
  provenance: {
    producedAt: string;
    configurationVersion: string;
    applicationVersion: string;
    vintage: string;
  };
  fallback: boolean;
}

export type AnswerView = { answer: DeliveredAnswer; wire: string };

// @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
function completeDelivery(a: Record<string, any>) {
  const has = (record: Record<string, unknown>, fields: string[]) =>
    record && fields.every((key) => Object.hasOwn(record, key));
  const forecast = (f: any) =>
    has(f, [
      "target",
      "startingPrice",
      "effectivePrice",
      "lower",
      "upper",
      "direction",
      "move",
      "confidence",
      "rationale",
    ]) &&
    f.confidence != null &&
    typeof f.rationale?.lowConfidenceWarning === "boolean";
  const local = a.localComponents;
  const amount = (value: unknown) =>
    typeof value === "string" && /^\d+(\.\d+)?$/.test(value);
  const source = (value: unknown) =>
    typeof value === "string" && value.trim().length > 0;
  const localEvidence =
    a.localRate === null
      ? local === null
      : amount(a.localRate) &&
        local &&
        amount(local.Revenue) &&
        amount(local.Units) &&
        /[1-9]/.test(local.Units) &&
        source(local.UnitsSource) &&
        source(local.RevenueSource) &&
        local.Market === a.requestedMarket &&
        local.Market !== a.basis?.market &&
        local.Brand === a.brand &&
        local.Competitor === a.competitor &&
        local.Currency === a.currency &&
        local.PriceBasis === a.basis?.metric &&
        local.WindowStart === a.basis?.windowStart &&
        local.WindowEnd === a.basis?.windowEnd;
  return (
    localEvidence &&
    has(a, [
      "code",
      "resourceId",
      "questionId",
      "requestId",
      "unit",
      "brand",
      "competitor",
      "requestedMarket",
      "decisionType",
      "basis",
      "currency",
      "price",
      "forecastId",
      "source",
      "forecast",
      "candidates",
      "groups",
      "simulation",
      "positionFailure",
      "simulationFailure",
      "groupingFailure",
      "groupingStatus",
      "renderedNarrative",
      "narrativeEvidence",
      "fallback",
      "provenance",
      "submittedQuestion",
      "regions",
      "marketParents",
      "localRate",
      "localComponents",
    ]) &&
    a.submittedQuestion?.trim() &&
    a.requestedMarket &&
    a.renderedNarrative &&
    Array.isArray(a.narrativeEvidence) &&
    a.narrativeEvidence.length &&
    has(a.basis, [
      "publicationId",
      "market",
      "origin",
      "target",
      "windowStart",
      "windowEnd",
      "metric",
    ]) &&
    a.basis.publicationId &&
    forecast(a.forecast) &&
    has(a.price, ["observation", "unavailableReason", "marginTargets"]) &&
    Array.isArray(a.price.marginTargets) &&
    (a.price.observation
      ? a.price.observation.effectivePrice != null &&
        a.price.observation.origin &&
        a.price.observation.source
      : a.price.unavailableReason) &&
    has(a.provenance, [
      "applicationVersion",
      "configurationVersion",
      "scoringDate",
      "producedAt",
      "interpreterModel",
      "narrativeModel",
      "vintage",
      "predictionModels",
      "predictionInvoked",
    ]) &&
    a.provenance.scoringDate &&
    a.provenance.vintage &&
    a.provenance.predictionModels &&
    typeof a.provenance.predictionInvoked === "boolean" &&
    Array.isArray(a.candidates) &&
    a.candidates.every(
      (c: any) =>
        has(c, [
          "candidateId",
          "displayLabel",
          "tradeOff",
          "currency",
          "effectivePrice",
          "priceGap",
          "relativePriceIndex",
          "confidence",
          "lowConfidenceWarning",
          "rationale",
        ]) &&
        c.tradeOff &&
        c.confidence != null &&
        typeof c.lowConfidenceWarning === "boolean" &&
        c.rationale &&
        [c.effectivePrice, c.priceGap, c.relativePriceIndex].every((m) =>
          has(m, ["value", "reason"]),
        ),
    ) &&
    a.marketParents &&
    Array.isArray(a.regions) &&
    a.regions.every(
      (r: any) =>
        has(r, [
          "market",
          "source",
          "forecastId",
          "forecast",
          "reason",
          "basis",
          "currency",
        ]) &&
        r.market &&
        (r.reason ||
          (r.currency && r.forecastId && r.basis && forecast(r.forecast))),
    )
  );
}

// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
function completeStages(answer: Record<string, any>) {
  const { candidates, groups, simulation, positionFailure, simulationFailure } =
    answer;
  if (!Array.isArray(candidates) || !Array.isArray(groups)) return false;
  if (positionFailure)
    return (
      !candidates.length && !groups.length && !simulation && !simulationFailure
    );
  const ids = new Set(candidates.map((c) => c?.candidateId));
  const members = groups.flatMap((g) => g?.memberIds ?? []);
  if (
    !ids.size ||
    ids.size !== candidates.length ||
    members.length !== ids.size ||
    new Set(members).size !== ids.size ||
    !members.every((id) => id && ids.has(id)) ||
    !groups.every((g) => Array.isArray(g?.memberIds) && g.memberIds.length) ||
    !candidates.every(
      (c) =>
        c?.displayLabel &&
        c.currency &&
        [c.effectivePrice, c.priceGap, c.relativePriceIndex].every(
          (x) => x?.value != null || x?.reason,
        ),
    )
  )
    return false;
  if (simulationFailure) return !simulation;
  for (const candidate of candidates) {
    if (candidate.effectivePrice.value == null)
      ids.delete(candidate.candidateId);
  }
  const confidence = simulation?.confidence;
  const outcomes = simulation?.outcomes;
  return (
    confidence?.issues &&
    confidence.evidence &&
    (confidence.score == null ||
      (Array.isArray(confidence.limitingConfidence) &&
        Array.isArray(confidence.limitingFreshness))) &&
    Array.isArray(outcomes) &&
    outcomes.length === ids.size &&
    outcomes.every(
      (o) =>
        ids.delete(o?.candidateId) &&
        Array.isArray(o.calls) &&
        o.calls.every((call: any) => call?.declaration?.version) &&
        [
          "share",
          "volume",
          "margin",
          "category_units",
          "category_growth",
          "revenue",
        ].every((k) => o.metrics?.[k]) &&
        Object.values(o.metrics).every(
          (metric: any) =>
            Array.isArray(metric?.inputs) &&
            (metric.value != null || metric.reason),
        ),
    )
  );
}

// @app-spec specs/application/product/trust-and-explainability/degraded-answer-behavior.md § Degraded Answer Behavior
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
export async function consumeQuestion(
  response: Response,
  display: (result: AnswerView) => void,
  acknowledge?: (answer: DeliveredAnswer) => Promise<void>,
): Promise<Clarification | undefined> {
  const wire = await response.text();
  // Preserve the supplied decimal digits. SimulationView consumes the original wire representation.
  const result = JSON.parse(
    wire,
    (_key, value, context?: { source: string }) => {
      if (typeof value !== "number") return value;
      if (!context) throw Error("This browser cannot preserve exact prices.");
      return context.source;
    },
  );
  if (!response.ok) throw Error(result.detail ?? "Question unavailable");
  if (result.field && Array.isArray(result.options)) return result;
  const forecast = result.forecast,
    rationale = forecast?.rationale;

  if (
    result.code !== "answer" ||
    !result.resourceId ||
    !result.questionId ||
    !result.unit ||
    (acknowledge && !completeDelivery(result)) ||
    !["Strategic", "Tactical"].includes(result.decisionType) ||
    !result.requestId ||
    !result.source ||
    typeof result.fallback !== "boolean" ||
    !result.groupingStatus ||
    !result.forecastId ||
    !result.currency ||
    !result.brand ||
    !result.competitor ||
    !["origin", "market", "target", "metric", "windowStart", "windowEnd"].every(
      (k) => result.basis?.[k],
    ) ||
    !["effectivePrice", "startingPrice", "lower", "upper", "direction"].every(
      (k) => forecast?.[k] != null,
    ) ||
    !rationale?.contributions ||
    !Object.keys(rationale.contributions).length ||
    !Object.keys(rationale.contributions).every(
      (k) => rationale.driverEvidence?.[k] != null,
    ) ||
    !result.provenance?.producedAt ||
    !result.provenance.configurationVersion ||
    !result.provenance.applicationVersion ||
    (result.narrativeEvidence != null &&
      !result.narrativeEvidence.every(
        (claim: any) =>
          typeof claim?.wording === "string" &&
          claim.wording.trim() &&
          Array.isArray(claim.fields) &&
          claim.fields.length &&
          claim.fields.every(
            (field: unknown) => typeof field === "string" && field.trim(),
          ),
      )) ||
    !completeStages(result)
  )
    throw Error("The answer is incomplete.");
  display({ answer: result, wire });
  if (acknowledge) {
    try {
      await acknowledge(result);
    } catch {
      throw Error("Answer received. Receipt confirmation is unavailable.");
    }
  }
}
