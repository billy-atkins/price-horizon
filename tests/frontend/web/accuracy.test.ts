import { coverageText } from "../../../frontend/web/accuracy";

// @app-spec specs/application/product/accuracy-governance.md § Tracking Forecast Accuracy
it("distinguishes a retained zero from complete evidence of no activity", () => {
  const coverage = {
    total: 0,
    earlier: 0,
    certified: 0,
    coveredFrom: "2026-05-15",
    until: "2026-06-01",
    complete: false,
  };
  expect(coverageText(coverage)).toContain("retained only");
  expect(coverageText(coverage)).toContain(
    "Zero does not establish no activity",
  );
  expect(coverageText({ ...coverage, complete: true })).not.toContain(
    "Incomplete",
  );
  expect(coverageText({ ...coverage, coveredFrom: coverage.until })).toContain(
    "No certified interval",
  );
});
