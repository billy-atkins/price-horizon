import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const web = new URL("../../../frontend/web/", import.meta.url);
const require = createRequire(new URL("package.json", web));
const { build } = await import(pathToFileURL(require.resolve("vite")));
const result = await build({
  root: fileURLToPath(web),
  configFile: false,
  logLevel: "silent",
  resolve: {
    alias: {
      "react-dom/client": require.resolve("react-dom/client"),
      react: fileURLToPath(new URL("node_modules/react/", web)),
    },
  },
  define: { "process.env.NODE_ENV": JSON.stringify("production") },
  build: {
    write: false,
    lib: {
      entry: fileURLToPath(new URL("simulation-harness.tsx", import.meta.url)),
      name: "simulationHarness",
      formats: ["iife"],
    },
  },
});
process.stdout.write(
  result[0].output.find((item) => item.type === "chunk").code,
);
