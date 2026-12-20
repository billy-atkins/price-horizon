import { createServer } from "node:http";

// Deterministic protocol fixtures for the browser clarification and forecast selection contracts.
const fixtures = new Map();
const browserQuestion = "Where will Competitor Brand's effective price be in Texas in 6 months for Brand A?";
fixtures.set(browserQuestion, { measures: ["effective price"], entities: ["Competitor Brand", "Brand A", "Texas"], competitor: "Competitor Brand",
  brand: "Brand A", market: "Texas", leadTime: { amount: 6, unit: "month" }, strategic: false, tactical: false });
for (const market of ["demo-market-1", "district", "ungrounded"]) {
  for (const [amount, unit] of [[1,"month"], [2,"month"], [30,"day"], [31,"day"], [9,"month"], [18,"month"]]) {
    fixtures.set(`Forecast demo-brand in ${market} for ${amount} ${unit}`, {
      measures: [], entities: ["Demo-Competitor", "Demo-Brand", market.toUpperCase()], competitor: "Demo-Competitor",
      brand: "Demo-Brand", market: market.toUpperCase(), leadTime: { amount, unit }, strategic: true, tactical: false });
  }
}
let narrationCalls = 0;
createServer(async (req, res) => {
  let body = "";
  for await (const chunk of req) body += chunk;
  const request = JSON.parse(body);
  // @app-spec specs/application/technical/query-service/intent-and-retrieval.md § Dynamic Retrieval and Weighting (when the question is asked) § Parallel evidence retrieval
  if (req.url === "/api/embed") {
    const expected = { Competitor: "demo-competitor", Brand: "demo-brand", Market: "demo-market-1",
      Metric: "effective-price-per-unit", WindowStart: "2026-11-01", WindowEnd: "2026-12-01" };
    res.writeHead(request.model === "fixture-model" && request.input === JSON.stringify(expected) ? 200 : 400,
      { "content-type": "application/json" });
    res.end(JSON.stringify({ model: request.model, embeddings: [[1, 0]] }));
    return;
  }
  // @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Narrative rendering
  if (request.format?.properties?.lead) {
    const rationale = JSON.parse(request.messages.at(-1).content);
    const valid = Object.keys(rationale).join(",") === "baseline,final,correction,contributions";
    res.writeHead(valid && ++narrationCalls <= Number(process.env.NARRATION_LIMIT ?? Infinity) ? 200 : 503, { "content-type": "application/json" });
    res.end(JSON.stringify({ model: "served-narrator-v3", message: { content: JSON.stringify({ lead: "price", driver: Object.keys(rationale.contributions)[0] }) } }));
    return;
  }
  const content = request.messages.at(-1).content;
  const question = content.split("\nQuestion: ")[1]?.split("\n")[0];
  const [base, measure] = question.split(" measuring ");
  const result = fixtures.get(base);
  const clarified = content.split("\nUser clarification: ")[1];
  const answer = measure && result ? { ...result, measures: [clarified ?? measure] } : result;
  res.writeHead(result ? 200 : 404, { "content-type": "application/json" });
  res.end(JSON.stringify({ model: "served-interpreter-v2", message: { content: JSON.stringify(answer) } }));
}).listen(11434, "0.0.0.0");
