## Project authoring skills

**Rule.** [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills`](/specs/methodology/spec-placement/technical-stack.md#project-authoring-skills)

### Script Checks

**Records:**
  - **Name:** independent-authoring-skill \
    **Tests:** Each entry under [`specs/methodology/spec-placement/technical-stack.md § The Technical Stack § Project authoring skills`](/specs/methodology/spec-placement/technical-stack.md#project-authoring-skills) has a nonempty `Use When` value. Its `Skill` is unique across the stack and identifies one direct child of [`.ai/skills/`](/.ai/skills) with readable instructions and no registration in the current registry. \
    **Reads:**
      - `application-specs`
      - `core-canon`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--show-authoring-skills`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--show-authoring-skills`
