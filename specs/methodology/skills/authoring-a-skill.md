## Authoring a Skill

A skill captures a procedure this project has already worked out, so the next agent does not rediscover it by repeating the mistakes that produced it. Each skill lives in its own directory under [`.ai/skills/`](/.ai/skills). A skill that is part of the methodology is registered by the test [`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills) states.

**A skill's name.** A skill is named verb-target. Its directory carries that name. The verb states the action, and the target states what it acts on. Someone scanning the skills' directories can then tell whether a skill applies without opening it. See example [`§ Authoring a Skill § Example of naming a skill for its action`](#example-of-naming-a-skill-for-its-action). See example [`§ Authoring a Skill § Example of naming a skill for its subject alone`](#example-of-naming-a-skill-for-its-subject-alone). The name's characters are written as [`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion) has kebab-case written. The skill has the same name everywhere else it appears.

**The entry point.** A skill is entered through its `SKILL.md`. It takes the Agent Skills format ([`specs/methodology/external-references.md § External References [Name: Agent Skills]`](/specs/methodology/external-references.md#external-references)). Its `SKILL.md` opens with YAML front matter carrying these fields:

**Reference Key:** Field \
**Required:** Holds, Most Characters

| Field | Holds | Most Characters |
|---|---|---|
| `name` | the name of the skill's directory | 64 |
| `description` | when the skill should run | 1,024 |

See example [`§ Authoring a Skill § Example of writing a triggering description`](#example-of-writing-a-triggering-description). A description that only names the subject leaves a reader guessing at the trigger, and removing that guess is the one thing a description exists to do.

**A skill's steps.** The steps sit under a `## Workflow` heading in the order they run, in the skill's `SKILL.md` and in each instruction file adding steps. Each step is a `###` heading or a bold lead-in. The check on a section stating operating rules finds there the step carrying its rules out, by the citation the step carries ([`specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section`](/specs/methodology/scope/rules-and-skills.md#what-covers-a-section)). A step carrying a check out names it as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has a check named where it runs.

**A rule kept elsewhere.** A skill gives each rule that governs its work, and that it does not keep itself, a point-of-use citation. The skill does not restate the rule, per [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact). Nor does it leave the rule out, which would send a cold agent to re-derive it. Beside the citation, the skill adds only what the cited section asks of a citing place. Such a rule lives in [`specs/AGENTS.md`](/specs/AGENTS.md) or [`specs/methodology/`](/specs/methodology), as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has a rule live. A skill cites into [`.ai/skills/`](/.ai/skills) only its own files. [`specs/application/`](/specs/application) holds no rules on how to work. A skill works on its files and never cites them for a rule.

**A rule a skill keeps.** A skill keeps only an operating rule no other skill needs, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has a rule live. The skill checks each rule it keeps, and the rule names that check beside it. [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest) decides whether a script or an agent makes the check. A script check is named by its script's flag. A semantic check is named by the Workflow step making it. The check takes no Check record, as [`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check) has it, so the script carrying it out cites nothing back.

**A skill's prose.** A skill is written for a cold agent, as [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) has it.

**An action the agent runs.** For work [`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`](/specs/AGENTS.md#agents-reason-scripts-do-the-rest) assigns to a script, give the agent the action and the point in the workflow where it runs.

**Tooling.** A skill's scripts go in a `scripts/` child directory. The entry-point script carries exactly the skill's own name. See example [`§ Authoring a Skill § Example of naming the entry script`](#example-of-naming-the-entry-script). Helpers sit beside it under their own names. Most skills will only ever have one script, and the convention costs nothing there. It earns itself in the rarer case of several. There, a name matching the skill's own tells an agent listing the directory, or a person browsing it, which file is the way in, without either having to read one. Apply the convention from the start rather than when another script appears, since by then the original is already named something else. An agent runs only a skill's entry script, so whatever a skill does is reached through the skill.

**Shared code.** Under [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § Scopes`](/specs/methodology/scope/what-spec-of-record-governs.md#scopes), code two skills share goes in [`.ai/skills/lib/spec-of-record/`](/.ai/skills/lib/spec-of-record). The code is a module of its own, named for what it does in Python's module form ([`specs/methodology/external-references.md § External References [Name: Python]`](/specs/methodology/external-references.md#external-references)), as `reading.py` or `design_documents/`. The skills' entry scripts import it. Two skills needing the same check share one copy of it rather than two that drift apart.

Of the shared library, [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § Scopes`](/specs/methodology/scope/what-spec-of-record-governs.md#scopes) assigns only that subdirectory to Spec of Record. A host project may keep its own modules beside it, even ones of the same name. A skill reads those files when they are project inputs. It never imports them as its shared code.

**Reading shared code.** When a module grows into a package, give the directory the module's name. Expose its public names in `__init__.py` so callers keep the same imports. Use `__main__.py` for a package run with `python -m`. Every other Python file in the package is private. Give its name a single leading underscore, as in `_index.py`. Name the file for its one responsibility. Within the package, use relative imports for these modules. Other packages and skill entry scripts use the public names exposed by `__init__.py`. Keep a small operation together when splitting it would make a reader follow more files to understand one decision. Test through the public names where the behavior belongs to the caller. A test that substitutes a dependency does so where the code uses it.

**No circular dependencies.** A module must never depend on itself through another module, even through an import inside a function. If two modules need each other, combine them into one module when they serve one responsibility. When they serve different responsibilities, move the capability both need into a third module that depends on neither caller. A reader can then follow a decision to its sources without returning to the starting point.

**Script length.** The audit lists each skill script or shared Python file whose physical line count exceeds the threshold in [`§ Authoring a Skill [Report: Long scripts]`](#authoring-a-skill). The author takes in the list as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) directs before judging where a reader has too much to take in. A count alone calls for no change.

**Reference Key:** Report \
**Required:** Physical Lines, Basis

| Report | Physical Lines | Basis |
|---|---|---|
| Long scripts | 1000 | A round estimate of when a reader may lose track of separate responsibilities in one file. Revisit it if the list routinely misses scripts readers find hard to follow. |

**Where a line stands.** One module of the shared code, [`.ai/skills/lib/spec-of-record/reading.py`](/.ai/skills/lib/spec-of-record/reading.py), works out where a line of a file stands and what form a Spec of Record address takes. Where a line stands is the headings it is under, and whether it is in running text, a heading, a table or a fenced block. A script that needs any of this takes it from that module, and keeps no reader of its own. Two readers of the same file drift apart, and two checks then answer differently of one file. The module reads a file as [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown) has it read. It reads a Spec of Record address as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) writes one. What a check judges of a file stays the check's own.

**Instruction files.** Instructions only some paths need go in a `references/` child directory, the name the Agent Skills format gives it. A file in it is an instruction file, and no reference. Each path has a file of its own. An agent loads that file at the step forking to it, as [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure) has an agent load what a step needs. So a path that does not need the instructions never loads them. Where a skill forks on the kind of specification, its instruction files for the kinds are `references/app-specs.md` and `references/canon-specs.md`.

**Form templates.** A form template a step fills goes in `references/` too. It takes the form [`specs/methodology/scope/form-templates.md § Form Templates`](/specs/methodology/scope/form-templates.md#form-templates) gives every form template.

**A skill's working files.** A skill's scratch space, its plans and any serving process's folder are directories of its own among the working files. They take the form [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) gives them.

**A script's actions.** Each action of a script is a flag, named verb-target as a skill is, such as `--check-design-form` or `--show-workstack`. An agent then reads what a run does from the flag alone. The target says what the action acts on, and the verb what kind of action it is:
- a check reports what is wrong;
- a show describes a state;
- a verb changing a file, such as stamp, says that it does.

A flag setting how an action runs, rather than choosing one, is named for what it holds, as `--output-directory`. Flags combine in one run, so a capability added is a flag added. A run naming no action prints the script's usage and exits 2. A flag's words are whole words. A flag is never taken abbreviated, since an abbreviation can mean more than one thing. So every run's command line says what it does.

**A skill's account of its script.** What a skill's text says its script does stays true of the script: each flag it names, and each row saying what the script checks or lists. A change to the script changes that account in the same change.

**Language and imports.** A script is written in Python. Wherever that is achievable, it imports only the standard library, the skill's own helpers beside its entry script, and the code the skills share. A script needing an install step will not run at the moment it is needed. So a script requires something external only where its capability needs it, and then does as [`§ Authoring a Skill § A Script Missing What It Requires`](#a-script-missing-what-it-requires) has it.

**A script's copy of the canon's values, or the canon read in place.** A script checks against values the canon states. It either keeps its own copy of them or reads them from the canon as it runs. It keeps a copy where a value gone missing would be a defect. The copy guards the methodology. An accidental change to the canon shows as a difference between the two. A deliberate change has to update the copy in the same change, since the canon rules its scripts, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has it. The change's effect on the script then falls within that change's scope. [`.ai/skills/lib/spec-of-record/source_text/_sections.py`](/.ai/skills/lib/spec-of-record/source_text/_sections.py) keeps the scopes' names and their parents as `SCOPES`. [`.ai/skills/lib/spec-of-record/project_scope/_scope.py`](/.ai/skills/lib/spec-of-record/project_scope/_scope.py) keeps the paths of the working files as `WORKING_FILE_PATHS`. The `scope_findings` check in [`.ai/skills/lib/spec-of-record/spec_rules/_skill_form.py`](/.ai/skills/lib/spec-of-record/spec_rules/_skill_form.py) reports any difference between those copies and the rules in [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) or [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) for the user to review. A value whose change is an editorial decision, as a word in a list a style check reads, is read in place. A copy there would only make each deliberate edit ask twice. A record type is read in place too, from its declaration ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). A construct's Reference Key is read in place from the field its definition declares ([`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct)). The check reads each declaration itself, so a declaration gone missing fails the check outright. A Decision Table of the canon a script runs as it checks is read in place too. Every script uses the same evaluator, `evaluate` in [`.ai/skills/lib/spec-of-record/modeling/_decision_tables.py`](/.ai/skills/lib/spec-of-record/modeling/_decision_tables.py). Both [`.ai/skills/lib/spec-of-record/modeling/__init__.py`](/.ai/skills/lib/spec-of-record/modeling/__init__.py) and [`.ai/skills/lib/spec-of-record/constructs/__init__.py`](/.ai/skills/lib/spec-of-record/constructs/__init__.py) expose that function. So the table decides each case as it is written, and no script holds a reading of a table of its own. A case the table decides by no row, or by two rows where its hit policy forbids it, is reported as the table's fault. Each copy carries a canon-spec annotation ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) above it, written as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code) writes one, citing the area its values come from. A cold agent then finds what the code stands for, and the audit confirms the area is still there.

**Where a script reads its forms and the project's data.** A script reads each form it reads from the canon standing beside its own code. That is the project's canon, or a copy's canon where the script runs from a copy of the project's files. It reads what it checks, searches or appends to from the root it is given. A few tables and record sections of the canon are not forms but the project's data, the subject a script reads of the project it is run over. A check reads such data from that project alone. Where the project holds none, the check reports it missing. Every other text of the canon a script reads is a form. The project's data:

**Reference Key:** Data \
**Required:** Held In

| Data | Held In |
|---|---|
| the table of working files | [`specs/methodology/working-files/kinds-of-working-file.md`](/specs/methodology/working-files/kinds-of-working-file.md) |
| the registry of skills | [`specs/methodology/skills/registered-skills.md`](/specs/methodology/skills/registered-skills.md) |
| the other names the glossary gives a term | [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) |
| the ledger of rules and the checks enforcing them | [`specs/methodology/scope/rules-and-skills.md`](/specs/methodology/scope/rules-and-skills.md) |
| the specification reading checks | [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks) |
| the limits of a share | [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share`](/specs/methodology/design-workflow/audit-assignment.md#the-limits-of-a-share) |
| the script checks of the specification audit that have no record | [`specs/methodology/audit-script-checks.md § Audit Script Checks`](/specs/methodology/audit-script-checks.md#audit-script-checks) |
| the checks of the code verification skill | [`specs/methodology/code-reading-checks.md § Code Reading Checks`](/specs/methodology/code-reading-checks.md#code-reading-checks) |
| the register of external standards | [`specs/methodology/external-references.md`](/specs/methodology/external-references.md) |
| the words and phrases the prose checks read | [`specs/methodology/spec-style/clear-prose.md`](/specs/methodology/spec-style/clear-prose.md) and [`specs/methodology/spec-style/what-a-finished-spec-reads-like.md`](/specs/methodology/spec-style/what-a-finished-spec-reads-like.md) |

**The checks a unit cites.** A unit of a skill's script, or of the code the skills share, carries out a check where it decides whether something the check tests holds. A unit deciding only part of what a check tests carries that part out. Such a unit carries a canon-spec annotation for each check it carries out, whole or in part. The annotation cites the check's record. Where the check has a table entry and no record, the annotation cites each section of the entry that the unit's part enforces. A test of the unit finds it by the same citation. The annotation sits as an app-spec annotation sits on the code carrying out its spec ([`specs/methodology/code.md § Citing the Specs From Code`](/specs/methodology/code.md#citing-the-specs-from-code)), so a cold agent finds which check the unit carries out.

A unit that decides nothing a check tests cites no check. Such a unit gathers what a check judges, hands on the findings of another unit, or does work no check tests. It may carry a canon-spec annotation citing the section whose rule it carries out. Such an annotation is right where the unit's own code does what that section says. No unit owes one.

**What went wrong.** A skill records what went wrong before it was written. It earns its length by naming those failures: the trap that only shows up at the wrong moment, and the fix that is not obvious from the symptom. Leave out what a reader can derive from the underlying tool's own documentation.

### A Script Missing What It Requires

A script that requires something external checks for all of it before it reads or writes. Where something is missing, the script may still reach the same answer by another path. That path can be a local tool the script did not look for first, or a way of getting the answer remotely or by hand that the skill documents. A script never carries on by a path giving a lesser answer, since its reader would take that answer as whole.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Everything it requires present?, Another path to the same answer?

| Everything it requires present? | Another path to the same answer? | The Script |
|---|---|---|
| true | - | runs |
| false | true | takes the other path and reports which one ran, so a reader knows what they are trusting |
| false | false | stops and tells the user what is missing, why the script needs it and, where it knows, how to install it |

### The Limit on Searches

The searches of a project all work on one limit, half the machine's processors, however many callers ask at once. A search of a copy of the project's files works on half the machine's processors too. A search a run of the tests makes works on the share [`§ Authoring a Skill § Script Tests § A Run`](#a-run) hands its process. [`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope) has each kind of search answered.

### Test Fixture

A Test Fixture ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is a record type. [`§ Authoring a Skill § Script Tests § Fixture`](#fixture) says where its records stand and how they are governed. [`§ Authoring a Skill § Script Tests`](#script-tests) says how a test takes one.

**The snippet.** It holds each part that a test reading it needs. It holds each part that its own form requires too. Without such a part it would hold a fault no test means. It holds nothing else. Context no test needs is cut, however plausible it reads. A snippet holding a fault on purpose departs from its form in that fault alone.

**The Holds.** It says what the snippet holds, as plain fact, and is true of the snippet. It names each part a test turns on. Where another fixture of the file holds nearly the same snippet, it names what sets its own apart. It calls the snippet neither right nor wrong, and names no test.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Test Fixtures \
**Reference Key:** Fixture

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Fixture | true | true | | text | its key, by which a test takes it |
| Holds | false | true | | text | what the snippet holds, said as this section has a Holds say it |
| Snippet | false | true | | text | what the tests read, Markdown or code or data of another language, in a fenced block naming its language |

### Script Tests

A script's tests ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) hold what the script does, so a change that breaks it is found by a run and not by the next design to use it. A script is its code together with each file of the canon it reads a form from as it runs, so a change to a form alone changes the script.

Compare each promised result with an assertion that would fail for a plausible defect. Branch coverage identifies decisions that execution reached and the paths it missed. A passing assertion establishes only the result it distinguishes.

**Performance measurements.** A separate benchmark may time operations, count work and compare measurements with a recorded baseline. Its workload checks establish that the inputs, results and coverage remain comparable. It can reject a changed workload or an exceeded budget. It gives no credit for a script check or action. A functional guarantee needs an independent pytest case even when the benchmark relies on that behavior.

**Where the tests stand.** The tests stand under [`tests/spec-of-record/`](/tests/spec-of-record). The registered runner's settings, `pytest.ini`, and what every test is handed, `conftest.py`, stand in the folder itself and nowhere else. The tests' code stands under `scripts/`. [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) gives the scopes the folder's files lie in. No file kept under the folder carries the name of an agent instructions file, `AGENTS.md` ([`specs/methodology/external-references.md § External References [Name: AGENTS.md]`](/specs/methodology/external-references.md#external-references)), so nothing looking for such a file by its name finds one there.

**The runner.** pytest ([`specs/methodology/external-references.md § External References [Name: pytest]`](/specs/methodology/external-references.md#external-references)) runs the tests. It finds, selects and runs each test, and writes the run's report. A test is written for pytest and uses pytest's own means for each thing pytest gives: finding and naming a test, handing a test what it needs, marking it, and running code before and after it. No set of tests holds a runner of its own.

**A set of tests.** A set of tests is a folder named for its script. It stands at `tests/spec-of-record/scripts/<script>/`, as `search/` is the search's. A test is a function named `test_` and what it holds, in a file of the set named `test_` and what its tests are of. The set's `conftest.py` says which files are its script's, by names written out at its top level:

**Reference Key:** Name \
**Required:** Holds

| Name | Holds |
|---|---|
| `SCRIPT_FILES` | a tuple of paths, the files holding the script's code. The runner follows the imports of these files and of the tests' files, through each module standing beside the importing file or in the code the skills share. So a case runs again where an imported module changes, whether or not the tuple names the module |
| `FORM_FILES` | a tuple of paths, each canon file the script reads a form from beside its own code, through the shared code as well. Each is named by its own path, and none by a folder's. A file is named for a form the script reads from it. Holding a table [`§ Authoring a Skill`](#authoring-a-skill) lists as the project's data is by itself no reason to name one |
| `ACTIONS_IN` | a path, the file of the script's code stating its actions |

A path of `SCRIPT_FILES` ending in a slash names each file beneath it.

The tests holding a check stand in each set whose script carries the check out, and in no other. A set's script carries a check out where its files hold the entry script of a skill responsible for the check. For a check with a record, those are the skills its Carried Out By names. For a check with a table entry alone, it is the skill responsible for the entry.

**The form of a script's actions.** A script holding tests states its actions in one form. The file its set names in `ACTIONS_IN` holds a tuple named `FLAGS` at its top level, with a row to each action, each row opening with the action's flag. So a check reads a script's actions from its file alone, running nothing.

**What a test says.** A test says what it holds by a canon-spec annotation and by pytest's markers, which `pytest.ini` declares:

**Reference Key:** Marker \
**Required:** Says

| Marker | Says |
|---|---|
| `action` | each action the individual case exercises, by the flag the script states the action under, whether the case calls the unit carrying the action out or runs the entry script with the flag |
| `passes` | that the test holds each action and each check it names in a case that passes. Where the marker is given names, the test holds the ones named that way, and no other |
| `reports` | that the test holds each action and each check it names in a case that reports. Where the marker is given names, the test holds the ones named that way, and no other |
| `reads` | the fixtures the test takes: a fixture file's name, then the key of each fixture taken from it |

A collected case identifies each snippet it exercises by fixture file and key. A case reads a snippet even where a helper hands it over. When a helper prepares several projects, each project carries the identities of its own inputs. A case receives those identities when it selects that project, whether the helper builds the project then or returns a cached copy.

Collection records the declarations without executing a case. During execution, the runner records the file and key when a case looks up a snippet or selects a cached project that used it. Preparing the dictionary of available snippets records no use. The runner identifies the case and each missing or unused declaration. For an undeclared key it names the fixture files that contain it.

A test holding a check carries a canon-spec annotation ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) for it. The annotation cites the same place as the annotation of the unit carrying the check out, which [`§ Authoring a Skill`](#authoring-a-skill) sets. It stands in the comment lines directly above the test, written as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code) writes one. What a test names is its actions and the checks it cites. A test of a shared unit that carries out neither an action nor a check names neither. A test's annotation says the test holds the check. It never counts as a unit carrying the check out.

**What the runner hands a test.** A test takes what it needs from what the runner hands it. What `conftest.py` hands a test that asks for it by name, as pytest has one ask:

**Reference Key:** Handed \
**Required:** Holds

| Handed | Holds |
|---|---|
| `work` | the test's own folder within the run's folder, empty as the test starts and removed as it ends |
| `fixtures` | each declared snippet, selected by its fixture file and key as `fixtures[file, key]`, or by `fixtures[key]` when one declared file supplies that key |
| `project_files` | the folder holding the files the tests are run from: the project root, or the folder of a copy of the project's files |
| `run_folder` | the run's folder |

A test builds everything it needs within `work`, or holds it in memory. It writes nowhere else. The project of fixtures it runs a script over is written within `work`. Where the test calls a unit that takes a scope, the project can be held in memory instead, and nothing is written. What several tests of one file share is built once within the run's folder, by a pytest fixture of that file.

The runner hands a test nothing that stands in for an assertion.

Each collected case counts as holding the action it exercises and the check its annotation cites. Some behavior is that work is skipped. A test of it can have the case fail as that work starts, even if the expected diagnostic is printed.

#### A Script Test's Shape

**What one test holds.** A test holds one behavior of one unit. It imports the unit from the code the skills share, or from its script's own code. It calls the unit with a small input. It asserts, by pytest's own `assert`, what the unit returns or writes. The cases of one behavior are handed to one test by pytest's parameters, each case a fixture or a value. Each case is a test of its own in the run's report. So a failing test names the behavior that broke, and a test reads in a few lines.

**An entry script's wiring.** A few tests run an entry script as a process of its own. They hold only its wiring: that the script takes an action's flag, reaches the unit carrying it out, prints what it gives and exits as it says. One test holds each such part. What the unit does is held by the tests calling it. Each is marked with the action the unit carries out, so those tests hold the action where it passes and where it reports.

**A test of what a unit does.** Such a test works with fixtures alone. What it searches, ranks, audits or validates is fixtures. It takes no file of the canon and no real working file as its subject. The project's data, each table [`§ Authoring a Skill`](#authoring-a-skill) lists as such, is given by fixtures too. The test places a fixture at the table's path. That fixture models the table as the test needs it, and is no file of the canon, even where a row of it is one the canon's own table holds. A project's working files are modeled by fixtures placed at the paths the skills write to. A test has the script read its forms from the canon as it stands, where [`§ Authoring a Skill`](#authoring-a-skill) has a script read them. It does so whether it calls a unit or runs an entry script. No project a test builds holds a file of the canon or a copy of the skills' code. A fault a check was once found with is held by a faulty fixture, the input the fault mishandled, which a test has the check report.

**A test of the project's own files.** The subject of such a test is how the files of the project stand, as that the tree of scopes places every tracked file. It reads the files in place and changes none. Its module declares that reach in `REPOSITORY_INPUTS`, as [`§ Authoring a Skill § Script Tests § When Script Tests Run § Test Result Reuse`](#test-result-reuse) has it declared.

**Variants of a case.** Each variant of a case is a fixture of its own, and no test alters a fixture's text to make one. What no fixture's text can hold is the test's to set. A value only a run gives, such as a revision or an entry's count, stands in the fixture as a placeholder the test fills. A placed file's line endings are the test's to set too.

**A test of a run.** No test runs the project's tests. A unit of a run, choosing what to run, sizing the run or reading its report, is held by calling it, never by starting a run. A test of an action that runs a set of tests has it run a set written as fixtures.

#### Fixture

Script tests store each fixture in a record of the form [`§ Authoring a Skill § Test Fixture`](#test-fixture) gives.

**The fixture files.** They stand under [`tests/spec-of-record/fixtures/`](/tests/spec-of-record/fixtures) and nowhere else. Each file there is a Markdown file of fixtures or the folder's index. A file of fixtures holds one `## Test Fixtures` section containing one `**Records:**` list and no other text. The opening heading and the list label each stand alone on their lines. A fixture's key is lower-case words joined by hyphens. A Snippet's fenced block stands in from the fixture's fields as a record's block does. A test is handed the block's text with that indent taken off. A snippet containing a closing fence of its own needs an outer fence long enough to enclose it.

**A fault in a fixture file.** An error anywhere in a fixture file prevents lookup in it and a keyed edit of it. A keyed edit, one naming a fixture by its key, leaves the whole file valid once made. [`§ Authoring a Skill § Script Tests § Fixture § The Line a Fault Is Reported On`](#the-line-a-fault-is-reported-on) gives the line.

**What governs a fixture.** A fixture is governed by the tests it serves. A scenario governs the test that carries it out in the same way ([`specs/methodology/acceptance-scenarios.md`](/specs/methodology/acceptance-scenarios.md)). The test says how it uses the fixture and what it expects of it, so one fixture may serve one test as text a check passes and another as text a check reports. A snippet states nothing. No reader holds it to be true, and it may break a rule of the canon for a spec on purpose. No fixture is written into a test's code.

**Finding a fixture.** A test reads an existing fixture where one already fits. An agent writing a test looks for one before it writes one. It reads the folder's index, then the Holds of the fixtures in the file the index points it to. Or it searches the fixture files ([`.ai/skills/search-spec-of-record-scope/`](/.ai/skills/search-spec-of-record-scope)). No fixture is changed to fit a second test. Where none fits as it stands, the test takes a new one.

**The folder's index.** `tests/spec-of-record/fixtures/index.md` lists each fixture file. It takes the form [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) gives an index: a title, and a table naming each file of the folder with its description. The form is stated here since that section's rule on a directory's index reaches the specs alone. A file's description says what its fixtures hold, fully enough for an agent to tell whether the file may hold a fixture it needs. It names no test, since which tests read a fixture is the tests' to say.

##### The Line a Fault Is Reported On

A fault in a fixture file is reported on one line, which the kind of fault decides:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The fault \
**Input Values:**
  - The fault: "a missing or incorrect heading", "an empty file", "an extra heading", "a missing closing delimiter", "any other fault"

| The fault | The Line |
|---|---|
| "a missing or incorrect heading" | the first nonblank line |
| "an empty file" | the file's first line |
| "an extra heading" | the line the heading stands on |
| "a missing closing delimiter" | the unmatched opening line |
| "any other fault" | the offending line |

#### A Run

**Starting a run.** The design script's `--check-tests` runs the tests, as [`§ Authoring a Skill § Script Tests § When Script Tests Run`](#when-script-tests-run) has it. For a manual run use the absolute bootstrap path from the `setup-spec-of-record` skill. Run from the root holding the files to be tested, including when that root is a copy. Keep any pytest filters after the test path.

```
<bootstrap> -E -s -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --launch-runtime -B -m pytest tests/spec-of-record
```

A manual run takes pytest's own ways of choosing tests, a file, a test or a word of a test's name. It also takes `--action` with a flag, for the tests naming that action, and `--script-check` with a check's Name, for the tests citing that check.

**Resource limits.** In a manual run and in the design script's, pytest and the commands started on its behalf leave keyboard focus with the person using the machine. A background run opens no visible terminal, even where a test starts another program. The run starts below ordinary priority, which its children inherit, so the system serves the person's work first.

The design script's run keeps the processes of tests it runs at once under half the machine's memory and half its processors, read from the machine as the run starts. It counts each process at its peak memory, with the search's model loaded, since the process loads the model after it starts. The run divides its half of the processors among the processes it starts. It hands each process its share, as the number of threads the search's model may work on. The search builds its model on that number, in that process and in a serving process that process starts. So a run made while a person works slows itself and not the person.

**Completion.** A run completes its selection. A manual run uses the person's selection. A design script run executes the cases still owed under [`§ Authoring a Skill § Script Tests § When Script Tests Run`](#when-script-tests-run). Duration never excuses a case. A skip, interruption, incomplete collection or failure at setup, execution or teardown leaves the case without a pass.

**Run folder.** A run writes only within its assigned folder. Refuse a design run if its folder is missing or invalid. Never redirect it to standalone storage. [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder`](/specs/methodology/working-files/kinds-of-working-file.md#a-designs-folder) names the folder. The runner's temporary folders and the run's report stand there. A test writes where [`§ Authoring a Skill § Script Tests`](#script-tests) has it write. A run compiles no module to a file, the tests' or the scripts'. It keeps no pytest cache. No setting of the runner names a place to write outside the folder. A look at the tests' coverage by the design script's `--show-test-coverage` runs no test, so it is no run: it collects what the runner finds within a folder the system makes for it outside the project, and removes that folder, writing nothing in the project.

**Project turn.** The runs of one project share one turn, the lock of one shared file, so one run at a time writes in the folder. A run a person or the design script starts takes the turn. The system frees the turn's lock as the run's process ends, however it ends. The file belongs to this project root. So a run never waits on a run of another project root, and neither ends nor clears anything of one. Archival takes the same turn, and waits for active child runs before it removes a finished design's folder.

**A run started by another run.** Such a child run takes no turn, since the run that started it holds the turn. It marks its folder with a lock of its own, and holds that lock until it ends. The mark holds a later run back even where the run that started the child was interrupted. A child may find, before it takes its lock, that the run that started it has ended. Another run may own the folder by then. So the child reports this and exits without writing.

A run taking the turn moves through its states:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| waiting for the turn | started, its turn not yet taken; where another run of the project root holds it, having said so and waiting for that run to end | true | false |
| waiting for started runs | holding the turn and waiting until no child run's mark is held across the project, those inside designs' folders included, having said so where one is held | false | false |
| clearing | holding the turn, ending each serving process an earlier run left within the folder, then clearing the temporary work earlier runs abandoned | false | false |
| running | holding the turn, writing within the folder | false | false |
| ended | its process gone, its turn freed | false | true |

**Table Name:** Transitions

| From | To | Trigger |
|---|---|---|
| waiting for the turn | waiting for started runs | it takes the turn |
| waiting for started runs | clearing | when not(child run marked?) |
| clearing | running | none |
| running | ended | its process ends |
| waiting for the turn | ended | its process ends |
| waiting for started runs | ended | its process ends |
| clearing | ended | its process ends |

**Cleanup.** A run removes its own temporary work on completion. Every clean-up keeps the shared turn file. Every clean-up keeps the last completed report and evidence within the selected output folder. A request that starts no tests leaves the report intact.

**Nested runs.** A child run clears only its own folder. It cannot publish results for its parent. So a test can start a run of a set written as fixtures, as [`§ Authoring a Skill § Script Tests § A Script Test's Shape`](#a-script-tests-shape) allows one, and read what it left.

**Run report.** The runner publishes `report.xml` in the run folder after a completed execution. The report holds to the schema of the JUnit XML report ([`specs/methodology/external-references.md § External References [Name: JUnit XML]`](/specs/methodology/external-references.md#external-references)). Each result the design script gives of a run is read from the report, never from the words a run prints. The results are the tests run, each test that failed with what it reported, and each test's time. A run leaving no report, or one out of the schema, is a run of tests that could not be run.

**Case identity.** A pass belongs to one completed case. The design script links the original JUnit result to the collected case and the inputs it exercised, including the runner and environment. A result needs an unambiguous identity. A failed case does not invalidate completed passes for other cases. An unexplained reversal remains visible in the run history.

**Publication.** Publishing a result takes the project's turn. Keep incomplete work separate from completed evidence. Interrupted writes leave the previous complete report readable. Retain the original result while a check relies on it. A manual run provides diagnostics.

##### Facts

**Records:**
  - **Name:** child run marked? \
    **Type:** boolean \
    **Means:** whether a child run holds its mark in any folder of the project, those inside designs' folders included

##### Script Checks

**Records:**
  - **Name:** test-results-read-from-the-report \
    **Tests:** each result is traceable to the original complete JUnit evidence for that case. A missing, inconsistent or malformed report cannot establish a pass. The design script reports any required execution that could not produce a valid report \
    **Reads:**
      - `canon-specs`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`

#### When Script Tests Run

**Selection inputs.** The design script's `--check-tests` selects the tests and runs them. For an audit, `SPEC_OF_RECORD_AUDIT_REPORT` identifies the report whose run supplies the case inventory. The apply copy is the project snapshot saved when applying began. A script's inputs include its implementation, its tests, the runner configuration, shared setup, fixtures and the forms it reads. A change to a cited rule reaches the tests and implementations linked to that rule. The builder checks whether their expectations still express the rule. A passing test alone cannot answer that question.

**Selecting the cases.** The builder recommends targeted tests. The design script chooses cases under [`§ Authoring a Skill § Script Tests § When Script Tests Run § The Cases to Run`](#the-cases-to-run). A request to run all tests leaves the choice of audit unchanged.

**Path validation.** `--check-tests` is given the paths of changed files, never a design. It decides every path before it runs a test, as [`§ Authoring a Skill § Script Tests § When Script Tests Run § A Path Given to the Tests`](#a-path-given-to-the-tests) has each decided. It reports each refused path with its reason. Any refusal prevents execution. This keeps an invalid request from appearing to pass. The output of `--check-tests` names each script whose tests it ran.

**Coverage checks.** The design script identifies the affected implementations on both sides of the change, including those reached only through removed or renamed tests, declarations or directories. For each surviving implementation it applies [`§ Authoring a Skill § Script Checks [Name: each-script-check-and-action-held-by-a-test]`](#script-checks-1), even when it reuses every result. It derives the obligations from the implementation independently of the remaining test sets. It reports every gap even if collection finds no case or the last set disappeared. For a changed script with no coverage obligation, the script reports an absence of tests for information. Its `--show-test-coverage` gives the same account for every script, including those without tests, and fails nothing.

A checking action reports when it finds what it checks for. An action that shows information passes when it displays the requested state or result. It reports when it displays the alternative or refuses the input. A search passes when it finds a match. It reports when it finds none.

**Folder checks.** The design script decides whether to check the tests folder independently of the number of cases that execute.
- **Tests changed?** Whether a path under [`tests/spec-of-record/`](/tests/spec-of-record) changed.
- **Tested script covered?** Whether the request covers a script with tests.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Tests changed?, Tested script covered?

| Tests changed? | Tested script covered? | Run folder checks |
|---|---|---|
| true | - | true |
| false | true | true |
| false | false | false |

The folder checks are:
- [`§ Authoring a Skill § Script Checks [Name: no-instructions-file-under-the-tests]`](#script-checks-1)
- [`§ Authoring a Skill § Script Checks [Name: fixtures-index-lists-its-folder]`](#script-checks-1)
- [`§ Authoring a Skill § Script Checks [Name: fixture-file-holds-fixtures-in-their-form]`](#script-checks-1)
- [`§ Authoring a Skill § Script Checks [Name: each-fixture-read-by-a-test]`](#script-checks-1)
- [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code § Script Checks [Name: canon-named-only-in-an-annotation]`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#script-checks)

**In a design and outside one.** The builder completes the semantic checks and the report checks independent of test results before starting script tests in each applied self-review pass, including passes proving fixes. The builder takes in those results under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). A flaw or harmful nit ends the pass before script tests because the fix would require another run. Any change to reviewed work reopens the affected checks. `--stamp-settled-report` verifies the required cases before stamping. [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) says what prevents a stamp. Outside a design, a direct edit of one of a script's files has its tests run before the user approves the edit, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits`](/specs/methodology/design-workflow/design-refactor-refine.md#direct-edits) has a direct edit made. A change to a script changes its tests in the same change.

##### The Cases to Run

The design script starts with the source [`§ Authoring a Skill § Script Tests § When Script Tests Run § Test Selection Baseline`](#test-selection-baseline) gives.
- **Audit cases?** Whether the source is the audit's case inventory.
- **Full run requested?** Whether the user chose fresh execution of the whole suite for this invocation. Set `SPEC_OF_RECORD_FULL_TESTS=1` for that invocation alone.
- **Affected set known?** Whether the script can bound the cases the changes affect.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Audit cases?, Full run requested?, Affected set known?

| Audit cases? | Full run requested? | Affected set known? | Selection |
|---|---|---|---|
| true | - | - | the cases in the inventory |
| false | true | - | every current case for fresh execution |
| false | false | false | every current case |
| false | false | true | the affected cases |

For a design the script compares each case with its last verified inputs. It also checks paths against the design baseline to catch new dependencies. Additions, deletions, renames, changes to shared inputs and indirect readers all count. The script keeps each obligation an earlier attempt left unresolved. A removed case supplies no evidence for another case.

##### A Path Given to the Tests

A path given to `--check-tests` is taken or refused by its answers to the questions:
- **A working file?** Whether the path names a working file, as [`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file) makes a file one.
- **A file of the project?** Whether the path names a file of the project as it stands.
- **A change of the work?** Whether the path names a file the work adds, edits or deletes, against the last commit or, without one, the copy kept for the design whose changes stand in the files ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes)).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** A working file?, A file of the project?, A change of the work? \
**Why:** The script asks first whether a path is a working file, since a working file is a file of the project and may be changed. No working file holds a script's file. It asks next whether the path names anything a script's file could be, a file as it stands or a change. A path is refused for the first reason alone, as [`specs/methodology/modeling-constructs.md § Constructs § Decision Table § A Request Turned Away`](/specs/methodology/modeling-constructs.md#a-request-turned-away) has the rows stand in the order the system checks.

| A working file? | A file of the project? | A change of the work? | The Path |
|---|---|---|---|
| true | - | - | refused as a working file |
| - | false | false | refused as naming neither a file nor a change |
| - | - | - | taken as a changed file |

##### Test Selection Baseline

The source says which cases or changed files the design script starts from:
- `paths` is the files whose paths it is given.
- `assignment` is the case inventory for the audit identified by `SPEC_OF_RECORD_AUDIT_REPORT`.
- `commit` is the files changed since the last commit, working files aside. The last commit is used before the apply copy, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) has it.
- `copy` is the files changed since the copy that section describes was kept.
- `all` is every file of the project.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Paths supplied?, Audit assigned?, Commit available?, Apply copy available?

| Paths supplied? | Audit assigned? | Commit available? | Apply copy available? | Source |
|---|---|---|---|---|
| true | - | - | - | paths |
| false | true | - | - | assignment |
| false | false | true | - | commit |
| false | false | false | true | copy |
| false | false | false | false | all |

##### Test Result Reuse

**Current results.** A required case needs a current pass. Decide each required case independently. Verify a pass against the original runner evidence for the same case and relevant inputs. Missing, damaged or stale evidence supplies no pass.

**An attempt after a pass.** A later attempt puts a previous pass in doubt before its execution starts. A manual attempt puts it in doubt from the start of setup. A known failure or interruption invalidates the passes it affects, even where its run cannot supply reusable successes. The runner records a manual attempt in the project's standalone evidence, so it reaches every design using that case.

**The caller's identifiers.** The test environment leaves out the identifiers a calling tool sets to trace its own work. A pass is matched by its case's inputs, the environment among them. With those identifiers in it, a pass recorded under one caller would not match under another.

**A module that inspects the repository.** The module declares that reach in its `REPOSITORY_INPUTS` tuple, so a change to what it inspects puts its passes out of date. The values the tuple can hold:

**Reference Key:** Value \
**Required:** Includes

| Value | Includes |
|---|---|
| `tracked paths` | the sorted paths under version control. Without version control, every path of the project but the working files |
| `skill scripts` | the paths and contents of Python files in the registered skills and their shared code |
| `test placement` | each suite declaration and the test sources that name fixture reads, since both determine which scopes contain a test |

Whether a case runs:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Fresh run requested?, Pass verified?, Later attempt in doubt?

| Fresh run requested? | Pass verified? | Later attempt in doubt? | Action |
|---|---|---|---|
| true | - | - | execute |
| false | false | - | execute |
| false | true | true | execute |
| false | true | false | reuse |

Group the cases to execute from each test file in one pytest process. Report which cases ran, which results were reused, which obligations remain open, the reasons, elapsed time and where the report stands. A failed or incomplete required case prevents acceptance. The builder takes failures in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) directs.

### Agent Evaluations

An agent evaluation (eval) measures how well an agent performs a task ([`specs/methodology/external-references.md § External References [Name: Agent evals]`](/specs/methodology/external-references.md#external-references)). A trial is one attempt. A grader assesses the resulting work against the task's success criteria. An eval of a semantic check measures whether the agent makes the judgment its rule requires.

**The task.** Give each case a stable identity, the governing check or task requirement, the input and starting state, and the allowed actions. Keep reference evidence and grading criteria separately identifiable so the agent receives only the material it would receive in use. Preserve the version of the cases and graders used for a comparison.

**A curated case.** Keep each curated offline case in a declaration of its own, in the form [`§ Authoring a Skill § Agent Evaluations § Offline Eval Case`](#offline-eval-case) gives. A code audit collects the declarations on the audited revision before the assignment and the grades are reconciled. An audit of the specs collects none, and neither runs nor grades a case.

**A trial.** Give the agent its ordinary instructions and tools in the stated environment. Record the case identity, configuration, observable task outcome and grading evidence. Start repeated trials in equivalent conditions. A workspace change needs evidence from the resulting state. Accept a different sequence of actions when it satisfies the task constraints.

**The grade.** Use a deterministic check for observable facts. For a judgment, describe the acceptable conclusions and supporting evidence in a rubric. Grade the decision and its grounds separately. Include a known violation and a valid alternative. A missed violation and an unwarranted finding identify different weaknesses. Calibrate a judgment-based grader against human-reviewed examples. Take in a trial's result as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. When a trial reveals an ambiguous input or an incorrect grading key, resolve the disagreement against the source. Record the grader error, and rerun the corrected case before using its score to compare agents.

**A failure.** An execution trace records observable actions, tool results and state changes available for inspection. Take in the failure as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Find the earliest discrepancy the evidence supports and record its consequence. Grade an individual action where the task constrains it. When the trace leaves the cause uncertain, keep that uncertainty with the result.

**When an evaluation is run.** An evaluation is run when something it measures changes: a check's method, a reader's brief, a limit a reader works within or the model a reader runs on.

**The first evaluations of an audit's reader.** They measure the figures [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § The Limits of a Share`](/specs/methodology/design-workflow/audit-assignment.md#the-limits-of-a-share) gives as guesses. They also measure whether one reader holds every reading check over a share, and what rank the search gives a planted second statement of a rule.

#### Offline Eval Case

An offline eval case is one curated case of an evaluation. Its declaration is a JSON file, `tests/spec-of-record/evals/<case-id>.json`, holding one record. The record is an object with a member for each field but Case, the member's key the field's name in lowercase. The filename gives Case.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Offline Eval Cases \
**Reference Key:** Case

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Case | true | true | | text | its key, the case's stable identity |
| Scope | false | true | | text | an array naming what the case measures, each item a sub-scope of the audit of the specs whose reader it measures, or `code` for a code audit |
| Checks | false | true | | text | an array of the governing checks |
| Task | false | true | | text | the task given to the agent, or its versioned source |
| Criteria | false | true | | text | the grading criteria, or their versioned source |

#### Compare Agent Versions

Run the baseline and candidate on the same representative tasks with the same grading criteria. Record the model, instructions, tools, starting environment and intended difference between versions. Repeat trials when outcomes vary. Report successes and attempts per task alongside the overall result. Include elapsed time and cost where measurable and identify missing measurements. Judge whether the observed difference supports adoption given variability, grader agreement and the trade-offs that matter for the task. Record an inconclusive result when the evidence cannot distinguish the versions.

#### Learn from Actual Use

Offline evaluations use curated tasks, and online evaluations assess actual runs ([`specs/methodology/external-references.md § External References [Name: Offline and online evaluation]`](/specs/methodology/external-references.md#external-references)). In Spec of Record, actual use includes an engineer evolving the canon and an engineer using it to change application specifications or code. Either kind of evaluation can take place in a local or cloud workspace.

When an actual run exposes a failure, take it in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. Preserve the smallest replayable input, starting conditions and evidence that demonstrate the issue. Stay within the access boundaries of the original work. Give the resulting regression case a link to the permitted failure evidence. Verify that it exposes the original outcome before comparing a candidate. A passing replay supports the fix on that case. Use evidence from subsequent actual work for a claim about improvement in use.

### Test Selection and Audit Coverage

**During the build.** Identify affected checks from changed behavior and shared dependencies. Follow changes in inputs, fixtures, governing rules, instructions, grading criteria or tools to the cases that rely on them. Plan the affected pytest cases during the build. [`§ Authoring a Skill § Script Tests § When Script Tests Run`](#when-script-tests-run) says which of them run for changed script files, and when. Run affected offline agent evals during the build. Widen the run when the dependency is uncertain.

**At final audit.** On the audited revision, identify every check required by the sub-scopes the run covers, as [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has a run cover them. Record the script cases for each check. Use the union of these obligations across those sub-scopes and preserve each association with its check. Verify each script pass against this revision under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Case Result`](/specs/methodology/working-files/check-evidence.md#audit-case-result). Execute the uncovered script cases on this revision. Use the scoped checks and their recorded case identities to reconcile the evidence.

**The reading at final audit.** A code audit also records the offline eval cases and the prescribed reading units for each check. It executes all required offline evals on this revision. It performs every prescribed reading, a check with no associated case among them, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has each check read. An audit of the specs runs no offline eval, and its reading is run as [`specs/methodology/design-workflow/audit-assignment.md § An Audit Assignment § An Audit's Run`](/specs/methodology/design-workflow/audit-assignment.md#an-audits-run) has it.

#### Audit Coverage Reconciliation

A script reconciles what a final audit owes with the evidence collected on the audited revision, since the files alone decide it. [`.ai/skills/audit-spec-implementation/`](/.ai/skills/audit-spec-implementation) does it for a code audit by its `--check-report`. [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) does it for an audit of the specs by its `--join-answers`. The records of [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks`](/specs/methodology/working-files/check-evidence.md#script-checks) say what each holds to. What the evidence means stays the reader's to judge. A passing case settles nothing about the relationship between two passages.

Each scoped check lists its associated case identities, including an empty list when it has none. Each obligation identifies a case or reading unit and the checks requiring it. Each result carries its identity and status on the audited revision. For a reading, use the judgment and unit together as its identity. In the code audit, each unit listed in Examined takes its status from the record's Result. In an audit of the specs, each judgment takes its status from the Result of its good kept answer, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has an answer good. A judgment owed an answer has no completed result, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a judgment owed. Where several good kept answers cover one judgment between them, its result is complete once each of them is. A finding is reported once against its judgment. A skip, an interruption, failed collection or an unavailable grader leaves the affected obligation without a completed result.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - scoped checks
  - obligations
  - results

**Output:**
  - failures
  - gaps
  - checks without cases

**Runs When:** a final audit's script reads the audit's report or its readers' answers

| Step | Action |
|---|---|
| 1 | Set completed to results[status = "passed" or status = "failed" or status = "satisfied" or status = "finding"] |
| 2 | Set failures to completed[status = "failed" or status = "finding"] |
| 3 | Set gaps to obligations[not(list contains(completed.identity, identity))] |
| 4 | Set checks without cases to scoped checks[count(case identities) = 0] |
| 5 | Report failures and gaps against their associated checks. |
| 6 | Report checks without cases as having no test case, alongside their prescribed reading results. End |

### Script Checks

**Records:**
  - **Name:** script-check-carried-out \
    **Tests:** each Script Check record standing in the specs is cited by a canon-spec annotation, as a unit carrying out a check cites its record. The annotation stands in the scripts of a skill the record's Carried Out By names, or in the code the skills share. A record in a fenced block is left out \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

  - **Name:** tests-pass-at-the-self-review \
    **Tests:** each required case has a current pass, on inputs that still match, both as `--check-tests` runs and as the report of an applied self-review or of a pass proving fixes is stamped. At a stamping, the report's semantic checks and its checks independent of the tests passed before any script test ran, as [`§ Authoring a Skill § Script Tests § When Script Tests Run`](#when-script-tests-run) has them ordered. The report's Script Output records the executions, the verified prior results and the outstanding cases \
    **Reads:**
      - `canon-specs`
      - `fixture-files`
      - `other`
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) `--check-tests`, `--stamp-settled-report`
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) `--check-tests`, `--stamp-settled-report`

  - **Name:** each-script-check-and-action-held-by-a-test \
    **Tests:** each check a unit of a script carries out is held by tests where it passes and where it reports. The check is read from the unit's canon-spec annotation, which names the check's record, or the section its table entry enforces where the check has no record. The tests cite the same place, and stand in the sets [`§ Authoring a Skill § Script Tests`](#script-tests) has a check's tests stand in. Each action the script states is held the same two ways by tests marked with the action. The script states its actions in the form that section gives. No test names a check, a section or an action its script does not hold. No test's citation counts as a unit's, as that section has it \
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
    **Tests:** each file standing in the tests' fixtures folder is the folder's index or a Markdown file of fixtures. A file of fixtures holds one records list under exactly one opening `## Test Fixtures` heading, and no other text, as [`§ Authoring a Skill § Script Tests § Fixture`](#fixture) has it. Each fixture gives the fields [`§ Authoring a Skill § Test Fixture`](#test-fixture) declares, its snippet in a fenced block naming its language \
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

### Example of naming a skill for its action

#### Example Introductions

**Records:**
  - **Name:** naming-a-skill-for-its-action \
    **Purpose:** Example to follow \
    **Expected Behavior:** Use a verb and a target.

#### Specimen

`author-mermaid-diagram` identifies the action and the diagram it creates.

### Example of naming a skill for its subject alone

#### Example Introductions

**Records:**
  - **Name:** naming-a-skill-for-its-subject-alone \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give the reader an action and a target. \
    **Warning Sign:** Neither name identifies what the skill does. \
    **Consequence:** A reader has to open the skill to choose it.

#### Specimen

`mermaid` and `diagrams` name subjects.

### Example of writing a triggering description

#### Example Introductions

**Records:**
  - **Name:** writing-a-triggering-description \
    **Purpose:** Example to follow \
    **Expected Behavior:** Name a circumstance in which to invoke the skill.

#### Specimen

```
description: Author or edit a Mermaid diagram. Use when adding a diagram to a document, changing an existing one, or when a content change may have left a diagram stale.
```

### Example of naming the entry script

#### Example Introductions

**Records:**
  - **Name:** naming-the-entry-script \
    **Purpose:** Example to follow \
    **Expected Behavior:** Match the basename of the entry script to its skill.

#### Specimen

[`.ai/skills/author-mermaid-diagram/scripts/author-mermaid-diagram.py`](/.ai/skills/author-mermaid-diagram/scripts/author-mermaid-diagram.py)
