## Content Meaning

### Example of matching headings and captions to their content

#### Example Introductions

**Records:**
  - **Name:** content-meaning \
    **Purpose:** Example to follow \
    **Expected Behavior:** A reviewer checks each heading and caption against the content it introduces.

#### Worked Example

The example invents a methodology with a style file. The file's Headings and Captions sections both use one rule. The rule stands in a section of its own beside them. The example shows the rule and check as excerpts. The rule's Check Reference leads to `Titles Stay Current` in `specs/methodology/rule-checks/titles-stay-current.md`.

```markdown
## Titles

### Headings

A heading names what its section holds, in the fewest words that say it. It stays current as `§ Titles § Titles Stay Current` has it.

### Captions

A caption names what its figure shows, then the figure's source after a colon. It stays current as `§ Titles § Titles Stay Current` has it.

### Titles Stay Current

A heading names its section as the file holds it now. A caption names its figure as the file holds it now. Neither names a version gone or one to come. A reader can then trust a title to describe what it titles.

```

The separate file `specs/methodology/rule-checks/titles-stay-current.md` identifies the rule once for the checks it holds. Its Rule citation leads to `Titles Stay Current` in `specs/methodology/style.md`.

```markdown
## Titles Stay Current

### Semantic Checks

**Records:**
  - **Name:** title-stays-current \
    **Tests:** each heading names what its section holds now, and each caption what its figure shows now, as the governing section has it \
    **Reads:**
      - `canon-specs`
      - `application-specs`

    **Carried Out By:**
      - `.ai/skills/check-depot-files/` Title currency

    **Unit:** per file \
    **Candidates:**
      - `.ai/skills/check-depot-files/` `--list-title-candidates`
```

Headings and Captions both use the rule, and neither owns it. [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) says where such a rule goes. This one stands under Titles, the nearest section enclosing both uses, and each use cites it.

The rule guards that what the specs say is true and current. Its check falls in content meaning, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has the area. Whether a title still names what it titles is a judgment the files do not encode. The check is therefore a Semantic Check. Its Unit has an agent read one file at a time. Its Candidates name the script that lists places for the agent to read. The skill's reading Title currency carries out the check.
