# PriceHorizon: Agent Instructions

## What this project is

PriceHorizon is a proposed technical approach to a Revenue Growth Management (RGM) problem: how an AI capability could answer plain-language business questions, such as a competitor pricing forecast, with a repeatable, evidence-grounded, layered answer. Acme AI is the fictional SaaS company behind the product. Billy Atkins wrote the working spec and supporting design research as an applied exercise in spec-driven system design.

## Product naming and positioning

- Product name: PriceHorizon. A single, standalone RGM offering, not a module extending or positioned against any other product.
- PriceHorizon owns the product vocabulary end to end, the natural language interface, the trust and confidence model, and the harmonized data foundation. The specs never describe it as consuming, extending, or surfacing through another platform's infrastructure.

## Spec of Record

This project is specified with Spec of Record, whose entry point is `specs/AGENTS.md`: read it before any work on a file in Spec of Record's scope. `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs` sets that scope.

## Project conventions

- Scaffold application code only when explicitly asked to build a prototype.
- This project's instructions are held to `specs/methodology/scope/agent-agnostic.md § Agent Agnostic`. Start with `setup-spec-of-record` as described in `README.md`.
