## Skill Form

This check reads each skill for its form, and reads the checks the canon records. It also reads the tests of the skills' scripts, the fixtures those tests read and, during design work, the index of the fixture files.

**Who gathers what is read.** Outside an audit, use the script to list the skills from [`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills). Use the test runner's declarations under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests) to find the tests reading each fixture. In an audit, the script supplies each unit under [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units), including the imports and the tests reading a fixture where needed.

### Rules and Operations

- **Each rule a skill states.** The reader says what kind of rule it is, by [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills). Report a restatement of a canon rule or a rule kept in the wrong place.
- **Each rule a skill keeps.** The reader confirms the rule names its check beside it, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) has a kept rule name it. A kept rule that names none is a finding.
- **Each skill, once, as a cold agent.** Against [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose), with any list of long sentences and of paths into the application specs as a guide.
- **Where a skill says its output, its plans and its serving process's files go.** Against the part of [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) that [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks § Skill form`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#skill-form) names for this check.

Read these cases against [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill):
- a step that applies a rule and gives it no point-of-use citation;
- a section stating operating rules that a Workflow cites only from steps that do not carry those rules out;
- a skill's description of what its script does that is no longer true of the script.

### Script Behavior

- **Each script's imports.** Against the standard-library rule of [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill), with any list of imports as a guide.
- **Each unit of a script, against the canon.** Against each section and each check its annotations cite, and against any other text of the canon the reader holds that states what the unit is to do. Which side of a disagreement is reported as the one to change is as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has it.

Read these cases against [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill):
- a script's copy of values the canon states that carries no canon-spec annotation, or one whose annotation points to an area the values do not come from;
- an annotation that cites a check its unit does not carry out, or a section whose rule its unit's own code does not do.

**Evidence for behavior.** Trace a skill's claim through the code it calls, including shared code. If the available implementation and exercising cases cannot settle the claim, leave the judgment open under [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units).

### Script and Test Wording

- **Each unit of a script or of a test's code, for its words.** The reader reads its names, comments and messages for an abbreviation the house coins without recording it, against [`specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation`](/specs/methodology/glossary/using-an-abbreviation.md#using-an-abbreviation). It reads them too for a glossary term used in another sense, against [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary). That section says when a word may stand in its ordinary sense. [`specs/methodology/semantic-check-methods/glossary-terms.md § Glossary Terms`](/specs/methodology/semantic-check-methods/glossary-terms.md#glossary-terms) says what is no finding, and what fixes each finding.

Check skill text and the comments and messages of scripts for American spelling and usage under [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose).

### Checks and Their Citations

- **The checks standing under each section.** Whether, between them, they enforce each of the section's rules, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section`](/specs/methodology/scope/rules-and-skills.md#what-covers-a-section) has them. Whether each check falls in one area, the area of the rule it enforces, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has it.
- **Each place that names a check standing as a record, or an action that makes many.** Against [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check), which says which places these are and what each names.

### Reading a Test

The script decides whether a test names an action or a Script Check the script holds. The reader checks what the code does against [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests). Read the test with its setup and assertions. Check whether it runs a process where a call would exercise the unit. Check the data for use of the canon or a real working file. Look for fixtures embedded in the code. Apply the exceptions in [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Script Test's Shape`](/specs/methodology/skills/authoring-a-skill.md#a-script-tests-shape).

### One Behavior

Under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Script Test's Shape`](/specs/methodology/skills/authoring-a-skill.md#a-script-tests-shape), identify the behavior the test exercises. Decide whether each case tests that behavior or introduces another.

### The Test Runner

Identify what runs the test, supplies its cases and decides success. Compare those mechanisms with the runner's own means under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests`](/specs/methodology/skills/authoring-a-skill.md#script-tests).

### The Claimed Behavior

Trace the action or check named by the markers and annotation to the call and the assertion. Under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Script Test's Shape`](/specs/methodology/skills/authoring-a-skill.md#a-script-tests-shape), identify a plausible failure of the promised behavior and decide whether that assertion would detect it.

### Reading a Fixture

Read the supplied snippet under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture`](/specs/methodology/skills/authoring-a-skill.md#fixture). Apply [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) when many tests read a fixture. The reader judges a fixture by no rule for a spec. A snippet that breaks one is no finding.

### The Fixture Description

Compare the snippet with its Holds under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture`](/specs/methodology/skills/authoring-a-skill.md#test-fixture). Report any detail the description claims that the snippet lacks.

### Use of a Fixture

Apply [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture`](/specs/methodology/skills/authoring-a-skill.md#test-fixture) to the snippet as a whole. Account for the parts needed for its form and for any deliberate fault. Report any other part that none of the supplied tests needs. For a shared snippet, check its history where available for changes made to accommodate another test under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture`](/specs/methodology/skills/authoring-a-skill.md#fixture).

### Reading the Fixture Index

During design work, compare the index description with the fixtures in its file as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture`](/specs/methodology/skills/authoring-a-skill.md#fixture) requires. [`specs/methodology/semantic-check-methods/index-descriptions.md § Index Descriptions`](/specs/methodology/semantic-check-methods/index-descriptions.md#index-descriptions) governs a separate reading of the descriptions.

### Descriptions of Fixtures

Read the Holds against [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture`](/specs/methodology/skills/authoring-a-skill.md#test-fixture). Look for a description that judges a snippet or names a test.

### Files Under the Tests

Check the projects a test builds for copies of canon files under [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Script Test's Shape`](/specs/methodology/skills/authoring-a-skill.md#a-script-tests-shape). In any file under the tests, including supporting documentation, apply [`§ Skill Form § Checks and Their Citations`](#checks-and-their-citations) to passages naming a recorded check or an action that makes checks.
