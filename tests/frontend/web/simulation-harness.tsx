import React from "react";
import { createRoot } from "react-dom/client";
import { SimulationView } from "../../../frontend/web/simulation-view";

const root = createRoot(document.getElementById("root")!);
export function render(json: string) {
  root.render(<SimulationView json={json} />);
}
