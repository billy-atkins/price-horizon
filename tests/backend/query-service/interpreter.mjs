import { createServer } from "node:http";

// Deterministic protocol fixtures for the browser clarification and forecast selection contracts.
const fixtures = new Map();
const browserQuestion = "Where will Competitor Brand's effective price be in Texas in 6 months for Brand A?";
fixtures.set(browserQuestion, { entities: ["Competitor Brand", "Brand A", "Texas"], competitor: "Competitor Brand",
  brand: "Brand A", market: "Texas", leadTime: { amount: 6, unit: "month" }, strategic: false, tactical: false });
for (const market of ["demo-market-1", "district", "ungrounded"]) {
  for (const [amount, unit] of [[1,"month"], [2,"month"], [30,"day"], [31,"day"], [9,"month"], [18,"month"]]) {
    fixtures.set(`Forecast demo-brand in ${market} for ${amount} ${unit}`, {
      entities: ["Demo-Competitor", "Demo-Brand", market.toUpperCase()], competitor: "Demo-Competitor",
      brand: "Demo-Brand", market: market.toUpperCase(), leadTime: { amount, unit }, strategic: true, tactical: false });
  }
}
createServer(async (req, res) => {
  let body = "";
  for await (const chunk of req) body += chunk;
  const question = JSON.parse(body).messages.at(-1).content.split("\nQuestion: ")[1]?.split("\n")[0];
  const result = fixtures.get(question);
  res.writeHead(result ? 200 : 404, { "content-type": "application/json" });
  res.end(JSON.stringify({ message: { content: JSON.stringify(result) } }));
}).listen(11434, "0.0.0.0");
