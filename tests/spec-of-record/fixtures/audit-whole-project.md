## Test Fixtures

**Records:**
  - **Fixture:** project-specs-index \
    **Holds:** an index of the specifications titled The Harbor Guide, a table of two rows naming a file `moorings.md` and a folder `methodology/` \
    **Snippet:**

      ```markdown
      # The Harbor Guide

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `moorings.md` | Where a boat may lie |
      | `methodology/` | How the guide is kept |
      ```

  - **Fixture:** project-methodology-index \
    **Holds:** an index titled Keeping the Guide, a table naming the folders `skills/`, `glossary/`, `scope/`, `working-files/` and `spec-style/` and the files `code-reading-checks.md`, `audit-script-checks.md`, `checks.md` and `external-references.md` and the folder `semantic-check-methods/` \
    **Snippet:**

      ```markdown
      # Keeping the Guide

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `skills/` | The skills the guide is kept with |
      | `semantic-check-methods/` | Reading methods |
      | `code-reading-checks.md` | Code checks |
      | `audit-script-checks.md` | Audit checks |
      | `checks.md` | How a check is recorded |
      | `glossary/` | The guide's terms |
      | `scope/` | What checks each of the guide's rules |
      | `working-files/` | What the guide's keepers write as they work |
      | `spec-style/` | How the guide is written |
      | `external-references.md` | The standards the guide follows |
      ```

  - **Fixture:** project-skills-index \
    **Holds:** an index titled Skills, a table of one row naming a file `registered-skills.md` \
    **Snippet:**

      ```markdown
      # Skills

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `registered-skills.md` | The skills registered to keep the guide |
      ```

  - **Fixture:** project-glossary-index \
    **Holds:** an index titled Glossary, a table of one row naming a file `glossary.md` \
    **Snippet:**

      ```markdown
      # Glossary

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `glossary.md` | The guide's terms and what each means |
      ```

  - **Fixture:** project-registry-of-one-skill \
    **Holds:** a registry titled Registered Skills, a section Skill Registrations of one record registering the skill `harbor-guide` \
    **Snippet:**

      ```markdown
      ## Registered Skills

      ### Skill Registrations

      **Records:**
        - **Skill:** harbor-guide \
          **The Rules It Serves:**
            - the guide's moorings
      ```

  - **Fixture:** project-glossary-of-one-term \
    **Holds:** a glossary titled Glossary, one table headed Term, Abbreviation and Definition of one row defining the term mooring with no abbreviation \
    **Snippet:**

      ```markdown
      ## Glossary

      | Term | Abbreviation | Definition |
      |---|---|---|
      | mooring | | A place a boat is made fast to, laid on the harbor's bed. |
      ```

  - **Fixture:** project-skill-file \
    **Holds:** a skill's file opening with front matter naming the skill `harbor-guide` and describing it in one sentence, then a section titled Workflow of one sentence \
    **Snippet:**

      ```markdown
      ---
      name: harbor-guide
      description: Keep the harbor guide's moorings in step with the harbor.
      ---

      # Harbor Guide

      ## Workflow

      Read the moorings, then walk the harbor.
      ```

  - **Fixture:** project-ignore-file \
    **Holds:** an ignore file of one line naming the folder `.ai/`, which holds the guide's working files \
    **Snippet:**

      ```text
      .ai/
      ```

  - **Fixture:** project-moorings \
    **Holds:** a Markdown file on a harbor's moorings of a title and one sentence \
    **Snippet:**

      ```markdown
      # Moorings

      Each boat takes one mooring.
      ```

  - **Fixture:** project-moorings-numbered \
    **Holds:** a Markdown file on a harbor's moorings of a title and a section whose heading opens with a number and a period \
    **Snippet:**

      ```markdown
      # Moorings

      ## 1. Swinging Moorings

      Each boat takes one mooring.
      ```

  - **Fixture:** project-moorings-counting-boats \
    **Holds:** a Markdown file on a harbor's moorings of a title and one sentence counting three boats and pointing at the moorings described above \
    **Snippet:**

      ```markdown
      # Moorings

      Three boats take the moorings described above.
      ```

  - **Fixture:** project-registry-of-three-skills \
    **Holds:** a registry titled Registered Skills, a section Skill Registrations of three records registering the skills `harbor-guide`, `audit-specs` and `audit-spec-implementation` \
    **Snippet:**

      ```markdown
      ## Registered Skills

      A skill is registered here.

      ### Skill Registrations

      **Records:**
        - **Skill:** harbor-guide \
          **The Rules It Serves:**
            - the guide's moorings

        - **Skill:** audit-specs \
          **The Rules It Serves:**
            - each rule the guide's files alone decide

        - **Skill:** audit-spec-implementation \
          **The Rules It Serves:**
            - the harbor's code
      ```

  - **Fixture:** project-scope-index \
    **Holds:** an index titled Scope, a table of one row naming a file `rules-and-skills.md` \
    **Snippet:**

      ```markdown
      # Scope

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `rules-and-skills.md` | What checks each of the guide's rules |
      ```

  - **Fixture:** project-skipped-steps \
    **Holds:** a Markdown file whose section Rules and Skills holds one sentence and a section Skipped Steps of one record, a term left undefined, its Sections citing `specs/methodology/glossary/glossary.md § Glossary` \
    **Snippet:**

      ```markdown
      ## Rules and Skills

      Each rule of the guide is checked by an audit or kept by a skill's step.

      ### Skipped Steps

      **Records:**
        - **Failure:** a term left undefined \
          **Sections:**
            - [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary)

          **Rule:** [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary) \
          **Leaves:** a mooring named by a word no reader is given \
          **Caught By:**
            - the harbor master
      ```

  - **Fixture:** project-working-files-index \
    **Holds:** an index titled Working Files, a table of one row naming a file `kinds-of-working-file.md` \
    **Snippet:**

      ```markdown
      # Working Files

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `kinds-of-working-file.md` | The files the guide's keepers write as they work |
      ```

  - **Fixture:** project-working-files \
    **Holds:** a Markdown file titled Working Files whose section Kinds of Working File holds a table of three rows naming the paths the skills write to, the folder `.ai/plans/`, the file `.ai/follow-ups.md` and the folder `.ai/tmp/` \
    **Snippet:**

      ```markdown
      # Working Files

      ## Kinds of Working File

      | File | Holds |
      |---|---|
      | `.ai/plans/` | the plans for laying out the moorings |
      | `.ai/follow-ups.md` | the moorings work left to do |
      | `.ai/tmp/` | each check's reports on the guide |
      ```

  - **Fixture:** project-spec-style-index \
    **Holds:** an index titled Spec Style, a table of two rows naming the files `clear-prose.md` and `what-a-finished-spec-reads-like.md` \
    **Snippet:**

      ```markdown
      # Spec Style

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `clear-prose.md` | The words the guide is written without |
      | `what-a-finished-spec-reads-like.md` | The phrases a finished page holds none of |
      ```

  - **Fixture:** project-clear-prose \
    **Holds:** a Markdown file titled Clear Prose whose section Clear Prose holds one sentence, a table named Emphasis Words of one term, truly, and a table named Generic Terms of one term, thing \
    **Snippet:**

      ```markdown
      # Clear Prose

      ## Clear Prose

      The guide names each mooring plainly.

      **Table Name:** Emphasis Words \
      **Reference Key:** Term

      | Term | Instead |
      |---|---|
      | truly | the plain claim |

      **Table Name:** Generic Terms \
      **Reference Key:** Term

      | Term | Instead |
      |---|---|
      | thing | the mooring's name |
      ```

  - **Fixture:** project-finished-style \
    **Holds:** a Markdown file titled What a Finished Spec Reads Like whose section of that name holds one sentence and a section Drafting Residue Patterns of one record quoting "used to lie" \
    **Snippet:**

      ```markdown
      # What a Finished Spec Reads Like

      ## What a Finished Spec Reads Like

      A finished page says how the harbor stands.

      ### Drafting Residue Patterns

      **Records:**
        - **Pattern:** A mooring's past \
          **Phrases:**
            - "used to lie"

          **Instead:** where the mooring lies
      ```

  - **Fixture:** project-register \
    **Holds:** a Markdown file whose section External References holds one record, a standard of tide tables the guide adopts \
    **Snippet:**

      ```markdown
      ## External References

      **Records:**
        - **Name:** Tide Tables \
          **Title:** the tide tables of the harbor's port authority \
          **Version:** 2026 \
          **URL:** `https://example.org/tide-tables` \
          **Access:** free \
          **Relation:** adopts \
          **Covers:** the times of each high and low water
      ```

  - **Fixture:** project-audit-skill \
    **Holds:** a skill's file naming the skill `audit-specs`, with a section Workflow and a section The audits holding a table of eleven checks, each reading `canon-specs` \
    **Snippet:**

      ```markdown
      ---
      name: audit-specs
      description: Audit the harbor guide against its rules. Use when the guide changes.
      ---

      # Audit the Harbor

      ## Workflow

      **Read the terms.** Walk the moorings knowing each term of `specs/methodology/glossary/glossary.md § Glossary`.

      ## The audits

      **Reference Key:** Check \
      **Required:** Reads, Unit, Method

      | Check | Reads | Unit | Read With | Found By | Method |
      |---|---|---|---|---|---|
      | Registry | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/registry.md` |
      | Glossary | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/glossary.md` |
      | Rules and skills | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/rules-and-skills.md` |
      | Working files | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/working-files.md` |
      | Clear prose | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/clear-prose.md` |
      | Finished style | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/finished-style.md` |
      | External references | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/external-references.md` |
      | Methods | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/methods.md` |
      | Checks | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/checks.md` |
      | Audit checks | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/audit-checks.md` |
      | Checks recorded | `canon-specs` | each file of the guide |  |  | `specs/methodology/semantic-check-methods/checks-recorded.md` |
      ```

  - **Fixture:** project-audit-skill-without-its-view \
    **Holds:** a skill's file naming the skill `audit-specs`, with a section Workflow and a section The audits of one sentence and no table \
    **Snippet:**

      ```markdown
      ---
      name: audit-specs
      description: Audit the harbor guide against its rules. Use when the guide changes.
      ---

      # Audit the Harbor

      ## Workflow

      **Read the terms.** Walk the moorings knowing each term of `specs/methodology/glossary/glossary.md § Glossary`.

      ## The audits

      Every reading check an audit of the harbor makes.
      ```

  - **Fixture:** project-audit-skill-without-its-audits \
    **Holds:** a skill's file naming the skill `audit-specs`, with a section Workflow and no section The audits \
    **Snippet:**

      ```markdown
      ---
      name: audit-specs
      description: Audit the harbor guide against its rules. Use when the guide changes.
      ---

      # Audit the Harbor

      ## Workflow

      **Read the terms.** Walk the moorings knowing each term of `specs/methodology/glossary/glossary.md § Glossary`.
      ```

  - **Fixture:** project-skill-naming-an-application-spec \
    **Holds:** a skill's file naming the skill `harbor-guide`, its section Workflow naming `specs/application/technical/harbor/tides.md` \
    **Snippet:**

      ```markdown
      ---
      name: harbor-guide
      description: Answer a question about the harbor. Use when a boat asks for a berth.
      ---

      # Guide the Harbor

      ## Workflow

      Read `specs/application/technical/harbor/tides.md` first.
      ```

  - **Fixture:** project-verify-skill \
    **Holds:** a skill's file naming the skill `audit-spec-implementation`, with a section Workflow of one sentence \
    **Snippet:**

      ```markdown
      ---
      name: audit-spec-implementation
      description: Check the harbor's code against the guide. Use when the code changes.
      ---

      # Verify the Harbor's Code

      ## Workflow

      Read the code, then the guide.
      ```

  - **Fixture:** project-reading-checks \
    **Holds:** the Specification Reading Checks table for the harbor project, each row reading `canon-specs` \
    **Snippet:**

      ```markdown
      ## Specification Reading Checks

      | Audit | Reads | Enforces |
      |---|---|---|
      | Registry | `canon-specs` | [`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills) |
      | Glossary | `canon-specs` | [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary) |
      | Rules and skills | `canon-specs` | [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) |
      | Working files | `canon-specs` | [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) |
      | Clear prose | `canon-specs` | [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose-1) |
      | Finished style | `canon-specs` | [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md § What a Finished Spec Reads Like`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md#what-a-finished-spec-reads-like-1) |
      | External references | `canon-specs` | [`specs/methodology/external-references.md § External References`](/specs/methodology/external-references.md#external-references) |
      | Methods | `canon-specs` | [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks), [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) |
      | Checks | `canon-specs` | [`specs/methodology/code-reading-checks.md § Code Reading Checks`](/specs/methodology/code-reading-checks.md#code-reading-checks) |
      | Audit checks | `canon-specs` | [`specs/methodology/audit-script-checks.md § Audit Script Checks`](/specs/methodology/audit-script-checks.md#audit-script-checks) |
      | Checks recorded | `canon-specs` | [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) |
      ```

  - **Fixture:** project-reading-units \
    **Holds:** the Reading Units table for the harbor project, each row giving one check of the reading checks its unit \
    **Snippet:**

      ```markdown
      ## Reading Units

      | Audit | Unit |
      |---|---|
      | Registry | each file of the guide |
      | Glossary | each file of the guide |
      | Rules and skills | each file of the guide |
      | Working files | each file of the guide |
      | Clear prose | each file of the guide |
      | Finished style | each file of the guide |
      | External references | each file of the guide |
      | Methods | each file of the guide |
      | Checks | each file of the guide |
      | Audit checks | each file of the guide |
      | Checks recorded | each file of the guide |
      ```

  - **Fixture:** project-code-checks \
    **Holds:** the verification table for the harbor project, of one check made by reading \
    **Snippet:**

      ```markdown
      ## Code Reading Checks

      | Check | How | Enforces |
      |---|---|---|
      | Terms defined | reading | [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary) |

      ```

  - **Fixture:** project-checks \
    **Holds:** a section titled Check of one sentence \
    **Snippet:**

      ```markdown
      ## Check

      A check tests the guide against a rule.
      ```

  - **Fixture:** project-audit-checks \
    **Holds:** a section titled Audit Script Checks holding a table of one row, which cites the section Workflow beneath it \
    **Snippet:**

      ```markdown
      ## Audit Script Checks

      | Check | Section |
      |---|---|
      | Workflow | [`§ Audit Script Checks § Workflow`](#workflow) |

      ### Workflow

      A reading follows its workflow.
      ```

  - **Fixture:** project-methods-index \
    **Holds:** an index titled Reading Methods, a table of two rows naming the files `reading-units.md` and `specification-reading-checks.md` \
    **Snippet:**

      ```markdown
      ## Reading Methods

      **Reference Key:** File \
      **Required:** Description

      | File | Description |
      |---|---|
      | `reading-units.md` | What one judgment is about |
      | `specification-reading-checks.md` | Reading checks |
      ```
