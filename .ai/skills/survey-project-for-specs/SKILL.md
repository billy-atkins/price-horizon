---
name: survey-project-for-specs
description: Survey a project with missing or partial application specs. Map its languages and declaration files, then prepare a brief for design-specs covering the stack, environments, project structure and remaining slices.
---

# Surveying a project for its specs

Survey an existing project with missing or partial application specs. Start with the technical files shared across product modules (`specs/methodology/spec-placement/product-module.md § A Product Module`). Gather evidence for the stack, environments and project structure. Divide the remaining work into slices for `design-specs`. Leave service operations, data models and fields for the design of each slice.

The script groups files by name and language without reading their contents. It limits the folder lines in the map and summarizes long lists. You identify the tools and read the declarations the first specs need (`specs/AGENTS.md § Constitutional Principles § Agents Reason, Scripts Do the Rest`).

Its output is one brief per run, a working file (`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`), with evidence for each shared file and the proposed slices. Writing those files is `design-specs`' work. The survey offers to start that work, and starts it only where the user agrees. The survey never writes under `specs/application/`.

## Workflow

Run every command from the project root, on the host (`specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill`). The script is `scripts/survey-project-for-specs.py`, and its `--help` gives its actions. It uses Git for ignore rules and the shared Markdown reader for maps and briefs. Take in the result as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Stop if the script cannot produce an equivalent map.

### Number the run

Each survey of a project is a run, numbered from 1, so two runs' briefs can be compared. Run the script with `--show-next-run <project>`. Take in the result as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Its answer is one more than the highest `-run-<n>` among the project's briefs in `.ai/plans/briefs/`, or 1 where there is none. Write the run's maps to `.ai/tmp/survey-project-for-specs/<project>-run-<n>/` and its brief to `.ai/plans/briefs/survey-<project>-run-<n>.md`, where `<project>` is the project's folder name in kebab-case. Leave every earlier run's brief as it stands.

### Map the project

Read Language evidence in the map before summarizing it. The map uses `.ai/skills/lib/languages.py` to give one source path per variant, including TSX and languages omitted from folder summaries. Confirm unresolved extensions against declarations and ownership. The provisional map establishes no audit boundary.

Follow `specs/methodology/code.md § Tests` when mapping Gherkin scenarios. Use the example paths and stack declarations to identify which part implements the steps.

    python -B .ai/skills/survey-project-for-specs/scripts/survey-project-for-specs.py --write-map .ai/tmp/survey-project-for-specs/<project>-run-<n>/map.md

Take in the result as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Read the whole map. The script reads paths and sizes, skips nested repositories and applies the project's ignore rules. It reports sizes from 10 KB. The folder budget can close a branch. For a closed branch the brief needs, repeat `--write-map` with `--folder <path>`.

Siblings of one shape share a line with up to 30 names. At each open folder the script keeps up to 39 declaration or grouped entries and summarizes the rest. It lists up to 10 ungrouped folders without declarations individually. Above 10 it combines them on one line naming the first 10. Each declaration list shows up to 14 names. A summary count signals omitted names. Check a focused map before inferring absence from a summary.

After the folders the script lists every README.md found, regardless of case, then up to 30 declaration names occurring in three or more folders.

### Rule out what is not the project's own

From the map, name each folder that is not the project's own code, and record it under Left out with why:
- Spec of Record's own files and tooling (`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`), and the agents' instructions and skills;
- a folder holding its own license or its own repository: code from elsewhere, vendored or downloaded;
- generated or downloaded output the ignore rules missed, such as a build's or a package manager's.

Keep the original map. Give each focused or filtered map a distinct filename. Where such folders crowd the map, map it again with `--exclude <folder>` for each.

### Read the declarations

Read every `README.md` the map lists in full. Before making calls, reconcile the paths you read with the README list in each map and read any you missed. A project often keeps one in each folder that matters, and they say what no declaration file does: what each part is, the services it needs, and the commands run to build, run and test it.

Recognize the tools from the names the map gives. Open the declaration files the brief's sections need:
- each that declares a build, a project or a workspace, with its language's and its framework's versions and the libraries that frame it;
- each that builds a container or runs services together, for what the parts rely on and how they run;
- each pipeline, and each file pinning a tool's version or configuring a lint, a format or a test tool;
- each that declares the tasks run on the project.

Open a code file only where no declaration file shows what runs together: the parts and their services are then wired in code. Read the code a README or a declaration names as wiring them, only for what it runs, the image and version of each, and which part reaches which, and record it under Left out.

Read one member of a line of one shape, not each. Read a large file, such as a lock file, only for what a section needs from it. Where the map leaves a question one file could settle, open it and record it under Left out.

### Make the calls the files allow

Defer questions the files leave open until `design-specs` takes the brief. Make each call from what was read, and give the files it rests on:
- which parts the stack holds: one for the projects a declaration file builds together, and one for each project alone, its tests with it;
- each project's Runs As;
- the part each folder of tests belongs in, and where each folder of code no part holds goes;
- whether each service is the stack's, relied on in every environment, or one environment's, such as a local stand-in;
- the environment names, and which environment is each Kind (`specs/methodology/spec-placement/environments.md § Environments`).

Where the files do not decide a call, make none: write it under Left Open, with what the files show of it. Take nothing for what a project or a service is for. `design-specs`' own research finds that.

### Write the brief

Copy `references/survey-brief-form-template.md` to the run's brief, and fill each section from the map and the declaration files read, as `§ The Survey's Brief` has it. These tables summarize the evidence available to the survey. Leave unsupported values unresolved, mark each affected cell and explain the gap under Left Open. Formal open questions belong in the later specs (`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`). Name every path in backticks from the project root. Place each folder the map shows in the section it informs, or rule it out under Left out with why.

Use `./` for the root. Expand grouped names and qualify loose names with their parent.

Check the completed brief with `--check-brief <file>`. Supply `--map <file>` for every map in the run, including the original before exclusions. Take in the result as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Resolve each reported error. Before reporting the brief, compare each inclusion and exclusion with the project evidence, verify the reason for each omission, check unresolved calls against Left Open and verify the slice order against dependencies.

**Cutting the slices.** A slice is the part of the project one `design-specs` run takes. The first is the shared slice: the stack, the environments and the project structure, drafted in the brief's first four sections, with whatever builds or runs the parts together. Then:
- one slice per part that starts a program or serves an API, with the libraries only it references;
- a library several parts reference is a slice of its own, taken before them;
- a part's tests go in its slice;
- projects that only a deployment or a run relates, and that no program starts, are sliced as a deployment or a run groups them, or the slicing is left open.

Give each slice its parts, its paths, the slices it relies on, and its place in the order.

### Report the brief

Ask the user, in these words, the brief's path filled in, and nothing more of the brief:

> The survey brief is available at `<the brief's path>`. Would you like me to create a design to bootstrap the application specs?
>
> A: Yes \
> B: No

Take in the answer as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` directs. Where the user answers yes, run `design-specs` for a new design of the application specifications' scope, named `bootstrap-application-specs-run-<n>` with the brief's own run number, so each run's design stands apart from any earlier run's, giving it the brief as the design's cited brief (`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`) and the uncovered work in the shared slice as the change it designs. Its Source quotes the user's yes, and its `## The Problem` is the standard statement, the brief's path filled in:

> The project has code that application specs do not yet cover. Establish the missing shared specifications while preserving any existing coverage. The survey's brief, [`<the brief's path>`](/<the brief's path>), records what the code holds, the slices the specs are to be written in, and what it leaves open.

`design-specs`' own workflow takes it from there, its goals agreed with the user and the brief's Left Open raised in its research. Where the user answers no, the survey ends: the brief stands for a later design.

## The Survey's Brief

Use the title Survey for Application Specs. Introduce the project by name, repository layout, run number, date and exclusions. Use one `##` heading for each section below, in order.

Give the source paths for each fact. Before reporting the brief, verify each claim, including each version and task, against the file it cites. Supply missing paths and move unsupported claims to Left Open.

**Reference Key:** Section \
**Required:** Holds

| Section | Holds | Informs |
|---|---|---|
| Parts | evidence about the parts, one for the projects a workspace builds together or for one project with its tests: each part's Part, Language, Framework, Build Tool, Test Framework, Code Roots and Excluded, each version the files give, the lint tools among its build tools. Framework holds what the part is built on and the libraries that shape how its code is written; a client library for a service the part reaches is no framework, but evidence of that service under What the parts rely on. Excluded holds each path from the project root, not an ignore pattern | `specs/methodology/spec-placement/technical-stack.md § The Technical Stack`, its parts |
| What the parts rely on | evidence about shared dependencies: each database, cache, queue or other service, by its Technology and Kind, with its version and the projects that reach it | `specs/methodology/spec-placement/technical-stack.md § The Technical Stack`, what the parts rely on |
| Environments | each environment with its Kind; the local environment's operating systems, its tools with their versions, and its build, lint and test tasks, each test task's targeted form; what each pipeline runs and on what | `specs/methodology/spec-placement/environments.md § Environments` |
| Project structure | a table of the projects: each project's Location, Runs As, what it ships as, and its tests; where projects meet, by a reference in a build or a name in configuration; which build together, run together and ship together; the folder conventions the paths follow | `specs/methodology/spec-placement/product-module.md § A Product Module § Project Structure` |
| Slices | each slice in its order, the shared one first: its parts, its paths, and the slices it relies on | the `design-specs` runs that write the application specs |
| Left Open | each call the files did not decide, with what they show of it, for `design-specs` to raise; `None open.` where there is none | gaps to investigate during design |
| Left out | what the survey did not read and why, each file it opened to settle a question; each folder ruled out, named with why; `None ruled out.` where there is none | |

## What the script does

**Reference Key:** Check \
**Required:** Effect

| Check | Effect | Enforces |
|---|---|---|
| `--write-map <file>` | Write the map to the file after a successful scan. Report any obstacle to a complete scan and leave the destination untouched on failure. | `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` |
| `--show-next-run <project>` | Show the next run number for this project under `.ai/plans/briefs/` as `§ Workflow § Number the run` defines it. | `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File` |
| `--check-brief <file>` | Check the seven sections against `§ The Survey's Brief` for order, uniqueness and content. Report unexpected sections, unfilled template placeholders and explicit folder paths from the supplied maps absent from the brief. | `specs/methodology/scope/form-templates.md § Form Templates` |
| `--map <file>` | Supply a map to the brief check. Repeat for each map in the run. |  |
| `--folder <path>` | Map only this folder under the root. |  |
| `--exclude <folder>` | Omit this folder. Repeat for each exclusion. |  |
| `--lines <n>` | Set the folder line budget. The default is 300. |  |
| `--root <folder>` | Map this project root. The default is the working folder. |  |
