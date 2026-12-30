## Citing From Code

**Rule.** [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)

### Script Checks

**Records:**
  - **Name:** canon-named-only-in-an-annotation \
    **Tests:** no comment and no docstring of a registered skill's scripts, of the code the skills share or of the tests' code names the canon on a line that is not a spec annotation, as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code) has code name a spec by an annotation alone. Naming the canon is naming a section of it by a section sign, or a file of it by its path or its file name. A comment is what Python's tokenizer finds to be one, after code on its line or on a line of its own. A docstring is what Python's parser finds to be one \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`
