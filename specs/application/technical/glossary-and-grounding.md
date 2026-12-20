## Guaranteed grounding

The governed business glossary resolves terms such as competitor brand, effective price, price gap and relative price index to their defined fields and measures. An unresolved term prompts a clarifying question before computation. The language model interprets the question and can explain retrieved facts and supplied figures. The workflow selects the stage. The stage's algorithm calls each versioned quantitative model when its inputs are needed.

[`specs/application/technical/architecture.md § Architecture Overview § Diagrams § Layer Composition`](/specs/application/technical/architecture.md#layer-composition) renders this.

## Effective price, defined

Effective price is list price minus trade promotion depth and rebates, plus any surcharges, per unit, over a stated time window. This is the metric Predict forecasts, defined for a business reader in [`specs/application/product/answer-engine/predict.md § Predict: what will the competitor do`](/specs/application/product/answer-engine/predict.md#predict-what-will-the-competitor-do). List price and promotional depth move on different cadences. List price moves rarely and deliberately, and promotional depth moves tactically and often. So a competitor's effective price can swing month to month while list price sits still for a year. The harmonized foundation carries the two components separately, as a list price series and a promotional depth series, instead of only the blended effective price. It does so because the forecasting mechanism in [`specs/application/technical/predict-computation.md § Predict Computation § Baseline forecast`](/specs/application/technical/predict-computation.md#baseline-forecast) needs to reason about each component on its own terms.
