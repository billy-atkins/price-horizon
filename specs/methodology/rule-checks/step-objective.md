## Step Objective

**Rule.** [`specs/methodology/working-files/design-plan-step.md § Design Plan Step § Step Objective`](/specs/methodology/working-files/design-plan-step.md#step-objective)

### Semantic Checks

**Records:**
  - **Name:** objective-serves-its-goals \
    **Tests:** each step Objective's State achieves something that every goal named in its Goals asks of the change, as the governing section has an Objective state the outcome its step achieves toward the goals it names \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per step Objective

  - **Name:** objective-states-an-outcome \
    **Tests:** each step Objective states the outcome its step achieves, by its meaning, at the grain of what its step decides, and never how the step is implemented. It fails where other text carrying the same outcome, in other wording, under another name or in another form, would leave it unmet, wording or a name the user chose aside. It also fails where it lists the edits its step makes, as the governing section has an Objective written too specifically \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per step Objective
