import { UnitFields } from "../../../frontend/web/unit-administration";
const { createRequire } = await vi.importActual<{
  createRequire(path: URL): (name: string) => {
    renderToStaticMarkup(element: ReturnType<typeof UnitFields>): string;
  };
}>("node:module");
const web = createRequire(
  new URL("../../../frontend/web/package.json", import.meta.url),
);
const { renderToStaticMarkup } = web("react-dom/server");

// @app-spec specs/application/product/tenant-administration/data-source-connections.md § Data Source Connections
it("takes a fresh credential only for enable and rotation", () => {
  const config = {
    name: "Unit",
    effectiveDetail: "info",
    terms: {},
    settings: {},
  };
  for (const action of ["enable", "rotate", "disable"] as const) {
    const html = renderToStaticMarkup(UnitFields({ action, config }));
    expect(html).toContain("ScanTrack");
    expect(html.includes('type="password"')).toBe(action !== "disable");
  }
});
