import { choose } from "../../../frontend/web/session";
// @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Session context
describe("clarification choices", () => {
  it("keeps a chosen unit for the session", () => {
    const result = choose(
      {},
      { field: "unit", lifetime: "session", prompt: "", options: ["east"] },
      "east",
    );
    expect(result.saved).toEqual({ unit: "east" });
    expect(result.request).toEqual(result.saved);
  });
});
