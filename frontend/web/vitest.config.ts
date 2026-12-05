import { defineConfig } from "vitest/config";
export default defineConfig({
  root: "../..",
  test: { globals: true, include: ["tests/frontend/web/**/*.test.ts"] },
});
