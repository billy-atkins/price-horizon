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
