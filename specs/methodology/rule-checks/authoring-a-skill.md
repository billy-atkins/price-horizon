## Authoring a Skill

**Rule.** [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill)

### Script Checks

**Records:**
  - **Name:** script-check-carried-out \
    **Tests:** each Script Check record standing in the specs is cited by a canon-spec annotation, as a unit carrying out a check cites its record. The annotation stands in the scripts of a skill the record's Carried Out By names, or in the code the skills share. A record in a fenced block is left out \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

  - **Name:** tests-pass-at-the-self-review \
    **Tests:** each required case has a current pass on matching inputs. The report's Script Output distinguishes executions, verified prior results and outstanding cases. The script matches each retained failed attempt to a Builder Check with a comparison and resolution. It checks the record even after a successful retry. The report preserves failed attempts separately under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run § A Failing Case During Application`](/specs/methodology/skills/authoring-a-skill.md#a-failing-case-during-application). The order of the checks follows [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) \
    **Reads:**
      - `canon-specs`
      - `fixture-files`
      - `other`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`, `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`, `--stamp-settled-report`

  - **Name:** each-script-check-and-action-held-by-a-test \
    **Tests:** each check a unit of a script carries out is held by tests where it passes and where it reports. The check is read from the unit's canon-spec annotation, which names the check's record, or the section its table entry enforces where the check has no record. The tests cite the same place, and stand in the sets [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests) has a check's tests stand in. Each action the script states is held the same two ways by tests marked with the action. The script states its actions in the form that section gives. No test names a check, a section or an action its script does not hold. No test's citation counts as a unit's, as that section has it \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`

  - **Name:** no-instructions-file-under-the-tests \
    **Tests:** no file kept under the tests' folder carries the name of an agent instructions file, `AGENTS.md`, as [`specs/methodology/external-references.md § External References [Name: AGENTS.md]`](/specs/methodology/external-references.md#external-references) gives it \
    **Reads:**
      - `canon-specs`
      - `fixture-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`

  - **Name:** fixtures-index-lists-its-folder \
    **Tests:** the fixture index lists each fixture file in the folder exactly once. Each listed file stands there. Each entry has a description cell \
    **Reads:**
      - `fixture-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`

  - **Name:** fixture-file-holds-fixtures-in-their-form \
    **Tests:** each file standing in the tests' fixtures folder is the folder's index or a Markdown file of fixtures. A file of fixtures holds one records list under exactly one opening `## Test Fixtures` heading, and no other text, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture`](/specs/methodology/skills/authoring-a-skill.md#fixture) has it. Each fixture gives the fields [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture`](/specs/methodology/skills/authoring-a-skill.md#test-fixture) declares, its snippet in a fenced block naming its language \
    **Reads:**
      - `fixture-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`

  - **Name:** each-fixture-read-by-a-test \
    **Tests:** each fixture standing in the tests' fixtures folder is read by a test of some set. Each fixture a test names stands there. The registered runner gives which test takes which fixture \
    **Reads:**
      - `canon-specs`
      - `fixture-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`
