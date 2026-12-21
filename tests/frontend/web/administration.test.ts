import {
  GrantSummary,
  submitMapping,
} from "../../../frontend/web/administration";
const { createRequire } = await vi.importActual<{
  createRequire(path: URL): (name: string) => {
    renderToStaticMarkup(element: ReturnType<typeof GrantSummary>): string;
  };
}>("node:module");
const web = createRequire(
  new URL("../../../frontend/web/package.json", import.meta.url),
);
const { renderToStaticMarkup } = web("react-dom/server");

// @app-spec specs/application/product/identity-and-access/identity-administration.md § Identity Administration
// @app-spec specs/application/technical/data-model.md § Core Data Model § Reference and Master Data § IdP Claim Mapping
it("distinguishes registration from membership when there are no units", () => {
  const grant = {
    resourceId: "a",
    claimValue: "registrars",
    role: "control_plane_admin" as const,
    installationPermission: "register_business_unit" as const,
    businessUnit: null,
  };
  const html = renderToStaticMarkup(GrantSummary({ grant }));
  expect(html).toContain("registrars");
  expect(html).toContain("Unit registration only · Installation");
  expect(
    renderToStaticMarkup(
      GrantSummary({
        grant: {
          ...grant,
          installationPermission: null,
          businessUnit: "demo-unit",
        },
      }),
    ),
  ).toContain("Control plane admin · demo-unit");
});

// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
// @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries § Operation replay
it("reuses the key and mapping body with the current access token", async () => {
  const send = vi
    .fn()
    .mockResolvedValueOnce(new Response(null, { status: 503 }))
    .mockResolvedValueOnce(new Response());
  vi.stubGlobal("fetch", send);
  try {
    const key = crypto.randomUUID();
    const body = JSON.stringify({
      revision: crypto.randomUUID(),
      action: "grant",
      claimValue: "analysts",
      role: "query_user",
      businessUnit: "demo-unit",
    });
    for (const token of ["initial", "renewed"]) {
      const result = await submitMapping("/identity-configuration", token, {
        key,
        body,
      });
      expect(result.status).toBe(token === "initial" ? 503 : 200);
      expect(send).toHaveBeenLastCalledWith("/identity-configuration", {
        method: "PATCH",
        headers: {
          Authorization: "Bearer " + token,
          "Content-Type": "application/json",
          "Idempotency-Key": key,
        },
        body,
      });
    }
  } finally {
    vi.unstubAllGlobals();
  }
});
