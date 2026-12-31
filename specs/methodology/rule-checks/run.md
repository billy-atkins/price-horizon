## A Run

**Rule.** [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run)

### Script Checks

**Records:**
  - **Name:** test-results-read-from-the-report \
    **Tests:** each result is traceable to the original complete JUnit evidence for that case. A missing, inconsistent or malformed report cannot establish a pass. The design script reports any required execution that could not produce a valid report \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`
