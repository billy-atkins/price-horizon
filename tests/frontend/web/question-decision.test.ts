import { choose } from "../../../frontend/web/session";
// @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Session context
describe("clarification choices", () => {
  it("overrides a conflicting decision for one question", () => {
    const saved = { decision: "Strategic" };
    const result = choose(
      saved,
      {
        field: "decision",
        lifetime: "question",
        prompt: "",
        options: ["Tactical"],
      },
      "Tactical",
    );
    expect(result.saved).toEqual(saved);
    expect(result.request.questionDecision).toBe("Tactical");
  });
});
