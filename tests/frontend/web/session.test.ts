import { AnswerPanel } from "../../../frontend/web/main";
import {
  consumeQuestion,
  choose,
  type AnswerView,
} from "../../../frontend/web/session";
const { createRequire } = await vi.importActual<{
  createRequire(path: URL): (name: string) => {
    renderToStaticMarkup(element: ReturnType<typeof AnswerPanel>): string;
  };
}>("node:module");
const web = createRequire(
  new URL("../../../frontend/web/package.json", import.meta.url),
);
const { renderToStaticMarkup } = web("react-dom/server");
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
// @app-spec specs/application/product/answer-engine/predict.md § Predict: what will the competitor do
// @app-spec specs/application/product/trust-and-explainability/guarantees.md § Guarantees This Answer Engine Makes
// @app-spec specs/application/technical/data-model.md § Core Data Model § Pipeline and Answer Artifacts § Delivered Answer
// @app-spec specs/application/technical/engineering-and-production-considerations.md § Engineering and Production Considerations § Security and governance § Delivery confirmation
// @app-spec specs/application/technical/query-service/layered-output-synthesis.md § Layered Output Synthesis (producing the answer) § Drill-down mechanics
describe("answer delivery", () => {
  const metric = {
    value: 10,
    reason: null,
    unit: "units",
    inputs: [],
    calculation: "projection",
  };
  const complete = {
    code: "answer",
    regions: [],
    marketParents: {},
    localRate: null,
    localComponents: null,
    positionFailure: null,
    simulationFailure: null,
    groupingFailure: null,
    resourceId: "delivery-1",
    questionId: "question-1",
    requestId: "question-1",
    source: "published-cell",
    fallback: false,
    groupingStatus: "succeeded",
    requestedMarket: "east",
    decisionType: "Strategic",
    unit: "east",
    submittedQuestion: "What price?",
    renderedNarrative: "Forecast: USD 10.",
    currency: "USD",
    brand: "Brand A",
    competitor: "Brand B",
    forecastId: "forecast-1",
    price: {
      marginTargets: [],
      unavailableReason: null,
      observation: {
        effectivePrice: 11,
        origin: "2026-12-01",
        source: "observations",
      },
    },
    provenance: {
      scoringDate: "2026-12-01",
      interpreterModel: "reader-v1",
      narrativeModel: "writer-v2",
      predictionModels: { volume: "v1" },
      predictionInvoked: false,
      producedAt: "2026-12-01",
      configurationVersion: "1",
      applicationVersion: "2",
      vintage: "today",
    },
    basis: {
      publicationId: "pub-1",
      origin: "2026-12-01",
      windowStart: "2027-01-01",
      windowEnd: "2027-02-01",
      market: "east",
      target: "2027-01-01",
      metric: "price",
    },
    narrativeEvidence: [
      { wording: "Forecast: USD 10.", fields: ["forecast.effectivePrice"] },
    ],
    forecast: {
      target: "2027-01-01",
      move: 1,
      effectivePrice: 10,
      startingPrice: 9,
      lower: 8,
      upper: 12,
      direction: "up",
      rationale: {
        lowConfidenceWarning: false,
        contributions: { cost: 1 },
        driverEvidence: { cost: { source: "cost series" } },
        sourceCredibilityReason: "Verified",
        triangulationReason: "Aligned",
      },
      confidence: 0.6,
    },
    candidates: [
      {
        candidateId: "a",
        displayLabel: "Hold",
        tradeOff: "Keep price",
        confidence: 0.5,
        lowConfidenceWarning: false,
        rationale: { source: "forecast-1" },
        currency: "USD",
        effectivePrice: metric,
        priceGap: { value: 0, reason: null },
        relativePriceIndex: { value: 100, reason: null },
      },
    ],
    groups: [{ memberIds: ["a"] }],
    simulation: {
      outcomes: [
        {
          candidateId: "a",
          metrics: {
            volume: metric,
            margin: metric,
            category_units: metric,
            category_growth: metric,
            share: metric,
            revenue: metric,
          },
          calls: [],
        },
      ],
      confidence: {
        score: 0.5,
        evidence: {},
        issues: {},
        limitingConfidence: [],
        limitingFreshness: [],
      },
    },
  };
  it.each([false, true])(
    "displays the original response before acknowledging a partial or full answer (%s)",
    async (partial) => {
      const body = JSON.stringify({
        ...complete,
        ...(partial
          ? { simulationFailure: "Simulation unavailable", simulation: null }
          : {}),
      }).replace("0.6", "0.600000000000000001");
      const display = vi.fn((view: AnswerView) =>
        renderToStaticMarkup(AnswerPanel({ view })),
      );
      const ack = vi.fn(async (answer) => {
        expect(display).toHaveBeenCalledTimes(1);
        const html = display.mock.results[0].value;
        expect(html).toContain("cost series");
        expect(html).toContain("USD 10");
        expect(html).toContain("Hold");
        expect(html).toContain(
          partial
            ? "Simulation unavailable"
            : "Projected outcomes by pricing option",
        );
        expect(answer.forecast.confidence).toBe("0.600000000000000001");
        expect(answer).toMatchObject({
          resourceId: "delivery-1",
          questionId: "question-1",
          unit: "east",
        });
      });
      await consumeQuestion(new Response(body), display, ack);
      expect(display.mock.calls[0][0].wire).toBe(body);
      expect(ack).toHaveBeenCalledTimes(1);
    },
  );
  it("does not acknowledge clarification, interrupted or incomplete content", async () => {
    const display = vi.fn(),
      ack = vi.fn();
    expect(
      await consumeQuestion(
        Response.json({ field: "unit", options: ["east"] }),
        display,
        ack,
      ),
    ).toMatchObject({ field: "unit" });
    await expect(
      consumeQuestion(new Response('{"code":"answer"'), display, ack),
    ).rejects.toThrow();
    await expect(
      consumeQuestion(Response.json({ code: "answer" }), display, ack),
    ).rejects.toThrow();
    for (const invalid of [
      { forecast: { ...complete.forecast, rationale: {} } },
      { simulation: null },
      ...Object.keys(complete.provenance).map((key) => ({
        provenance: { ...complete.provenance, [key]: undefined },
      })),
      ...Object.keys(complete.candidates[0]).map((key) => ({
        candidates: [{ ...complete.candidates[0], [key]: undefined }],
      })),
      { decisionType: undefined },
      { requestedMarket: undefined },
      { submittedQuestion: null },
      { narrativeEvidence: [{ wording: "Forecast", evidence: ["price"] }] },
      { groups: [{ memberIds: ["unknown"] }] },
    ]) {
      await expect(
        consumeQuestion(
          Response.json({ ...complete, ...invalid }),
          display,
          ack,
        ),
      ).rejects.toThrow("incomplete");
    }
    expect(display).not.toHaveBeenCalled();
    expect(ack).not.toHaveBeenCalled();
  });
  it("recovers the original warning and labels missing retained evidence", async () => {
    for (const threshold of [0.6, undefined]) {
      const saved = {
        ...complete,
        submittedQuestion: undefined,
        requestedMarket: "district",
        forecast: {
          ...complete.forecast,
          confidence: 0.59,
          rationale: {
            ...complete.forecast.rationale,
            lowConfidenceWarning: undefined,
            WarningThreshold: threshold,
          },
        },
      };
      let html = "";
      await consumeQuestion(Response.json(saved), (view) => {
        html = renderToStaticMarkup(AnswerPanel({ view }));
      });
      expect(html).toContain("Original question wording unavailable");
      expect(html).toContain(
        threshold ? "Low confidence" : "Warning assessment unavailable",
      );
      expect(html).toContain("Regional reference");
      expect(html).toContain("district");
    }
  });
  it("preserves legacy evidence and identifies each missing warning input", async () => {
    for (const [score, threshold, saved, expected] of [
      [
        undefined,
        undefined,
        undefined,
        "original score and threshold are missing",
      ],
      [undefined, 0.6, undefined, "original score is missing"],
      [0.59, undefined, undefined, "original threshold is missing"],
      [undefined, undefined, true, "Low confidence."],
      [undefined, undefined, false, "no low-confidence warning"],
    ] as const) {
      const legacy = {
        ...complete,
        price: undefined,
        requestedMarket: undefined,
        renderedNarrative: undefined,
        narrativeEvidence: undefined,
        forecast: {
          ...complete.forecast,
          confidence: score,
          rationale: {
            ...complete.forecast.rationale,
            WarningThreshold: threshold,
            lowConfidenceWarning: saved,
          },
        },
      };
      let html = "";
      await consumeQuestion(Response.json(legacy), (v) => {
        html = renderToStaticMarkup(AnswerPanel({ view: v }));
      });
      expect(html).toContain(expected);
      expect(html).toContain("Original requested market unknown");
      expect(html).toContain("Original Brand A price evidence unavailable");
      expect(html).toContain("Original narrative unavailable");
      expect(html).toContain("Forecast range");
    }
  });
  it("shows the local estimate with both component sources", async () => {
    const local = {
      ...complete,
      requestedMarket: "district",
      localRate: 8,
      localComponents: {
        Market: "district",
        Brand: complete.brand,
        Competitor: complete.competitor,
        Currency: complete.currency,
        PriceBasis: complete.basis.metric,
        WindowStart: complete.basis.windowStart,
        WindowEnd: complete.basis.windowEnd,
        Revenue: 80,
        Units: 10,
        RevenueSource: "sales extract",
        UnitsSource: "volume extract",
      },
    };
    const display = vi.fn(),
      ack = vi.fn();
    for (const localComponents of [
      null,
      {},
      ...Object.keys(local.localComponents).map((key) => ({
        ...local.localComponents,
        [key]: undefined,
      })),
      { ...local.localComponents, Units: 0 },
      { ...local.localComponents, UnitsSource: " " },
      { ...local.localComponents, Currency: "EUR" },
    ]) {
      await expect(
        consumeQuestion(
          Response.json({ ...local, localComponents }),
          display,
          ack,
        ),
      ).rejects.toThrow("incomplete");
    }
    expect(display).not.toHaveBeenCalled();
    expect(ack).not.toHaveBeenCalled();
    await consumeQuestion(Response.json(local), display, ack);
    expect(ack).toHaveBeenCalledOnce();
    await consumeQuestion(Response.json(local), (v) => {
      const html = renderToStaticMarkup(AnswerPanel({ view: v }));
      expect(html).toContain("Local estimate · USD 8 per unit");
      expect(html).toContain("sales extract");
      expect(html).toContain("volume extract");
      expect(html).not.toContain("Regional reference");
    });
  });
  it("nests reported country, state and metro forecasts in the saved map", async () => {
    const region = (market: string, effectivePrice: number) => ({
      market,
      source: "published-cell",
      currency: "USD",
      forecast: { effectivePrice },
    });
    const report = {
      ...complete,
      basis: { ...complete.basis, market: "US" },
      requestedMarket: "US",
      marketParents: { Texas: "US", Austin: "Texas" },
      regions: [region("Austin", 8), region("Texas", 9)],
    };
    await consumeQuestion(Response.json(report), (v) => {
      const html = renderToStaticMarkup(AnswerPanel({ view: v }));
      expect(html).toMatch(
        /<summary>US<\/summary>.*USD 10 per unit.*<summary>Texas<\/summary>.*USD 9 per unit.*<summary>Austin<\/summary>.*USD 8 per unit/,
      );
    });
  });
  it("keeps an unpriced option and its reason without a simulated outcome", async () => {
    const unavailable = { value: null, reason: "Missing comparable price" };
    const answer = {
      ...complete,
      candidates: [
        {
          ...complete.candidates[0],
          effectivePrice: unavailable,
          priceGap: unavailable,
          relativePriceIndex: unavailable,
        },
      ],
      simulation: { ...complete.simulation, outcomes: [] },
    };
    const ack = vi.fn();
    await consumeQuestion(
      Response.json(answer),
      (view) =>
        expect(renderToStaticMarkup(AnswerPanel({ view }))).toContain(
          "Missing comparable price",
        ),
      ack,
    );
    expect(ack).toHaveBeenCalledOnce();
    await expect(
      consumeQuestion(
        Response.json({ ...answer, simulation: complete.simulation }),
        vi.fn(),
        ack,
      ),
    ).rejects.toThrow("incomplete");
    expect(ack).toHaveBeenCalledOnce();
  });
  it("keeps the answer without resubmitting after a failed acknowledgement", async () => {
    const display = vi.fn(),
      ack = vi.fn().mockRejectedValue(new Error("disconnected"));
    const submit = vi.fn(() => Response.json(complete));
    await expect(consumeQuestion(submit(), display, ack)).rejects.toThrow(
      "confirmation",
    );
    expect(submit).toHaveBeenCalledTimes(1);
    expect(ack).toHaveBeenCalledTimes(1);
    expect(display).toHaveBeenCalledTimes(1);
  });
});
