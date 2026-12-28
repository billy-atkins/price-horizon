---
name: survey-project-for-specs
description: Survey a project with missing or partial application specs. Map its languages and declaration files, then prepare a brief for design-specs covering the stack, environments, project structure and remaining slices.
---

# Surveying a project for its specs

Survey an existing project with missing or partial application specs. Start with the technical files shared across product modules (`specs/methodology/spec-placement/product-module.md § A Product Module`). Gather evidence for the stack, environments and project structure. Divide the remaining work into slices for `design-specs`. Leave service operations, data models and fields for the design of each slice.

The script groups files by name and language without reading their contents. It limits the folder lines in the map and summarizes long lists. You identify the tools and read the declarations the first specs need (`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`).

Its output is one brief per run, a working file (`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs`), with evidence for each shared file and the proposed slices. Writing those files is `design-specs`' work, which `§ Workflow § Report the brief` offers to start. The survey never writes under `specs/application/`, which `§ Workflow § Report the brief` confirms.

## Workflow

Run every command from the project root, on the host (`specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill`). The script is `scripts/survey-project-for-specs.py`, and its `--help` gives its actions. It uses Git for ignore rules and the shared Markdown reader for maps and briefs.

### Number the run

Each survey of a project is a run, numbered from 1, so two runs' briefs can be compared. Run the script with `--show-next-run <project>`, where `<project>` is the name of the project's folder, converted as `specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion` has a name converted. The script refuses a name in any other form, a path among them. Take in the result as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Its answer is one more than the highest `-run-<n>` among the project's briefs in `.ai/plans/briefs/` and its `archive/`. Where the project has no brief there, its answer is 1.

What the run writes goes in two places:
- its maps in `.ai/tmp/survey-project-for-specs/<project>-run-<n>/`, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space` has a skill keep its output;
- its brief at `.ai/plans/briefs/survey-<project>-run-<n>.md`, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs` has a brief saved.

Leave every earlier run's brief as it stands, which `§ Workflow § Report the brief` confirms.

### Map the project

Write the run's map of the project:

    python -B .ai/skills/survey-project-for-specs/scripts/survey-project-for-specs.py --write-map .ai/tmp/survey-project-for-specs/<project>-run-<n>/map.md

Take in the result as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Stop where the script reports that it could not complete the map.

The script reads paths and sizes, skips nested repositories and applies the project's ignore rules. The map is evidence for the brief alone, and sets no boundary for an audit. How it shortens what it shows:
- It holds a budget of folder lines, which `--lines` sets. A folder the budget has no room to open is closed: its line says so, and the folders in it have no lines.
- Siblings of one shape share a line with up to 30 names.
- At each open folder the script keeps up to 39 declaration or grouped entries and summarizes the rest.
- It lists up to 10 ungrouped folders without declarations individually. Above 10 it combines them on one line naming the 10 that hold the most files.
- Each declaration list shows up to 14 names.
- It reports sizes from 10 KB.

After the folders the script gives the languages under `Language evidence`, then every `README.md` found, regardless of case, then up to 30 declaration names occurring in three or more folders.

Read the whole map. A summary count signals omitted names. For each closed folder the brief needs, write a focused map, a map of that folder alone, by `--write-map` with `--folder <path>`. Check a focused map before inferring absence from a summary.

Read `Language evidence` before summarizing the languages. It gives one source path per variant from `.ai/skills/lib/languages.py`, including TSX and languages omitted from folder summaries. Confirm unresolved extensions against declarations and ownership.

Follow `specs/methodology/code.md § Tests` when mapping Gherkin scenarios. Use the example paths and stack declarations to identify which part implements the steps.

### Rule out what is not the project's own

From the map, name each folder that is not the project's own code, and record it under `Left out` with why:
- Spec of Record's own files and tooling (`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`), and the agents' instructions and skills;
- a folder holding its own license or its own repository: code from elsewhere, vendored or downloaded;
- generated or downloaded output the ignore rules missed, such as a build's or a package manager's.

Keep the original map. Give each focused or filtered map a distinct filename. `--write-map` refuses a file that already stands, so no later map replaces an earlier one. Where such folders crowd the map, map it again with `--excluded-folder <folder>` for each.

### Read the declarations

Read every `README.md` the map lists in full. Before making calls, reconcile the paths you read with the README list in each map and read any you missed. A project often keeps one in each folder that matters, and they say what no declaration file does: what each part is, the services it needs, and the commands run to build, run and test it.

Recognize the tools from the names the map gives. Open the declaration files the brief's sections need:
- each that declares a build, a project or a workspace, with its language's and its framework's versions and the libraries that frame it;
- each that builds a container or runs services together, for what the parts rely on and how they run;
- each pipeline, and each file pinning a tool's version or configuring a lint, a format or a test tool;
- each that declares the tasks run on the project.

Open a code file only where no declaration file shows what runs together: the parts and their services are then wired in code. Read the code a README or a declaration names as wiring them, only for what it runs, the image and version of each, and which part reaches which, and record it under `Left out`.

Read one member of a line of one shape, not each. Read a large file, such as a lock file, only for what a section needs from it. Where the map leaves a question one file could settle, open it and record it under `Left out`.

### Make the calls the files allow

Make each call from what was read, and give the files it rests on. The calls:
- which parts the stack holds, as `specs/methodology/spec-placement/technical-stack.md § The Technical Stack` has a part;
- each project's Runs As;
- the part each folder of tests belongs in, and where each folder of code no part holds goes;
- whether each service is the stack's or one environment's, such as a local stand-in, as `specs/methodology/spec-placement/technical-stack.md § The Technical Stack` tells the two apart;
- the environment names, and which environment is each Kind (`specs/methodology/spec-placement/environments.md § Environments`).

Where the files do not decide a call, make none, and write it under `Left Open` as `§ The Survey's Brief` has it. The brief says nothing of what a project or a service is for, which a reading of `§ Workflow § Write the brief` checks. `design-specs`' own research finds that.

### Write the brief

Copy `references/survey-brief-form-template.md` to the run's brief, and fill each section from the map and the declaration files read, as `§ The Survey's Brief` has it. Place each folder the map shows in the section it informs, or rule it out under `Left out` with why.

The brief summarizes the evidence available to the survey. Leave a value no file supports unresolved, mark its cell, and explain the gap under `Left Open`. Formal open questions belong in the later specs (`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`).

Name every path in backticks from the project root, and the root as `./`. Expand grouped names and qualify loose names with their parent.

Cut the slices by `§ Workflow § Write the brief § A Project's Slice`. A slice is the part of the project one `design-specs` run takes. The shared slice comes before every other. It takes the stack, the environments and the project structure, drafted in the brief's `Parts`, `What the parts rely on`, `Environments` and `Project structure`, with whatever builds or runs the parts together.

Check the completed brief with `--check-brief <file>`. It reads every map in the run's folder that `§ Workflow § Number the run` names, the folder found from the brief's name. Take in the result as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Resolve each reported error. Then check by reading what the script does not:
- each claim, including each version and task, against the file it refers to, supplying a missing path and moving a claim no file supports to `Left Open`;
- each inclusion and exclusion against the project's evidence, and the reason for each omission;
- each unresolved call against `Left Open`;
- each project's slice against `§ Workflow § Write the brief § A Project's Slice`, and the slice order against dependencies;
- the whole brief for any statement of what a project or a service is for, which comes out.

#### A Project's Slice

The slice a project goes in, the shared slice aside, is decided by its answers to this section's questions. The reading that closes `§ Workflow § Write the brief` checks each project's slice against them. The questions:
- **A part's tests?** Whether the project holds the tests of a part.
- **Starts a program or serves an API?** Whether it is itself a part that runs.
- **Parts referencing it.** How many parts reference it.
- **Grouped by a deployment or a run?** Whether a deployment or a run groups it with other projects.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A part's tests?, Starts a program or serves an API?, Parts referencing it, Grouped by a deployment or a run? \
**Input Values:**
  - Parts referencing it: "none", "one", "several"

| A part's tests? | Starts a program or serves an API? | Parts referencing it | Grouped by a deployment or a run? | Its Slice |
|---|---|---|---|---|
| true | - | - | - | its part's slice |
| false | true | - | - | a slice of its own |
| false | false | "one" | - | the slice of the part referencing it |
| false | false | "several" | - | a slice of its own, taken before the parts referencing it |
| false | false | "none" | true | one slice with the projects the deployment or the run groups it with |
| false | false | "none" | false | left open, under `Left Open` |

### Report the brief

Confirm that the run's maps and its brief are the only files the survey wrote. Then ask the user one question word for word, with the brief's path filled in and nothing more of the brief:

> The survey brief is available at `<the brief's path>`. Would you like me to create a design to bootstrap the application specs?
>
> A: Yes \
> B: No

Take in the answer as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Where the user answers no, the survey ends: the brief stands for a later design.

Where the user answers yes, run `design-specs` for a new design of the application specifications' scope. What the design is given:
- its name, `bootstrap-application-specs-run-<n>` with the brief's own run number, so each run's design stands apart from any earlier run's;
- the brief, as the brief the design refers to (`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § Briefs`);
- the uncovered work in the shared slice, as the change it designs;
- its Source, quoting the user's yes;
- its `## The Problem`, the standard statement with the brief's path filled in.

The standard statement:

> The project has code that application specs do not yet cover. Establish the missing shared specifications while preserving any existing coverage. The survey's brief, [`<the brief's path>`](/<the brief's path>), records what the code holds, the slices the specs are to be written in, and what it leaves open.

`design-specs`' own workflow takes it from there, its goals agreed on with the user and the brief's `Left Open` raised in its research.

## The Survey's Brief

The brief is titled `Survey for Application Specs`. Its introduction, a paragraph, gives the project's name, whether it is one project or a monorepo, the run's number and date, and the folders the maps excluded. Each fact gives its source paths. The reading that closes `§ Workflow § Write the brief` checks the introduction and the source paths. Each section this section's table names has a `##` heading, in the table's order, which `--check-brief` checks:

**Reference Key:** Section \
**Required:** Holds

| Section | Holds | Informs |
|---|---|---|
| Parts | evidence about the parts: a row for each part, in the columns `specs/methodology/spec-placement/technical-stack.md § The Technical Stack` gives its table of the parts, with each version the files give. Under the table, a line for each folder of tests and each folder of code no part holds says where it goes. A client library for a service a part reaches is evidence of that service, under `What the parts rely on` | `specs/methodology/spec-placement/technical-stack.md § The Technical Stack`, its parts |
| What the parts rely on | evidence about shared dependencies: a row for each database, cache, queue or other service the parts rely on in every environment, by its Technology and Kind, with its version and the projects that reach it. Under the table, a line for each service only some environments use names those environments | `specs/methodology/spec-placement/technical-stack.md § The Technical Stack`, what the parts rely on |
| Environments | each environment with its Kind; the local environment's operating systems, its tools with their versions, and its build, lint and test tasks, each with its command, and each test task's targeted form; what each pipeline runs and on what | `specs/methodology/spec-placement/environments.md § Environments` |
| Project structure | a table of the projects, headed Project, Location, Runs As, Ships As and Tests; a line for each place projects meet, by a reference in a build or a name in configuration; which build together, run together and ship together; the folder conventions the paths follow | `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure` |
| Slices | each slice in its order: its parts, its paths, and the slices it relies on | the `design-specs` runs that write the application specs |
| Left Open | each call the files did not decide, with what they show of it, for `design-specs` to raise; `None open.` where there is none | gaps to investigate during design |
| Left out | what the survey did not read and why, each file it opened to settle a question; each folder ruled out, named with why; `None ruled out.` where there is none | |

## What the script does

**Reference Key:** Check \
**Required:** Effect

| Check | Effect | Enforces |
|---|---|---|
| `--write-map <file>` | Write the map to the file after a successful scan. Report any obstacle to a complete scan and leave the destination untouched on failure. | `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires` |
| `--show-next-run <project>` | Show the next run number for this project, counting its briefs in `.ai/plans/briefs/` and its `archive/`, as `§ Workflow § Number the run` defines it. |  |
| `--check-brief <file>` | Check the brief's sections against `§ The Survey's Brief` for order, uniqueness and content. Report unexpected sections, unfilled template placeholders and explicit folder paths from the maps of the brief's run absent from the brief. Report a run holding no map. | `specs/methodology/scope/form-templates.md § Form Templates` |
| `--folder <path>` | Map only this folder under the root. |  |
| `--excluded-folder <folder>` | Omit this folder. Repeat for each exclusion. |  |
| `--lines <n>` | Set the folder line budget. The default is 300. |  |
| `--root <folder>` | Map this project root. The default is the working folder. |  |
