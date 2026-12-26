---
name: setup-spec-of-record
description: Check access to project skills and prepare or repair a Spec of Record workspace for local diagram rendering, offline search and the required tests. Use for first-time workspace setup, missing prerequisites, or Windows long-path setup.
---

# Set up a Spec of Record workspace

## Workspace prerequisites

- Private Python, uv and Git.
- Node.js and npm for `@mermaid-js/mermaid-cli`, whose `mmdc` executable renders a local PNG.
- The Python search packages `fastembed`, `numpy`, `sqlite-vec`, `tree-sitter`, `tree-sitter-language-pack`, `markdown-it-py` and `uniseg`, plus the SQLite capabilities and local model listed by `python -B .ai/skills/search-spec-of-record-scope/scripts/search-spec-of-record-scope.py --check-requirements`.
- pytest for required test collection.

Each package's Version in `specs/methodology/external-references.md § External References` gives its required major.minor release series. `--launch-runtime` reports Python, or a Python package, that is missing or outside its series. `--check-workspace` reports on the rest, uv aside, as `§ Workflow § Check the workspace` says. Take in each report as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `§ Workflow § Offer to install or repair` says how one is repaired.

## Workflow

### Check access to the project skills

Check whether the current agent lists the skills in `specs/methodology/skills/registered-skills.md § Registered Skills`. Check the source of each discovered skill against this checkout, resolving any directory link. If native discovery is available and a skill is missing or comes from another checkout, identify the project-local files or links the agent needs. Preserve existing user configuration and report any conflict that needs the user's decision.

In a Git checkout, settle each path a discovery file or link needs by `§ Workflow § Check access to the project skills § A Discovery Path`, before creating anything there. Create the discovery files or links once their paths are ready.

For each registered skill whose native entry you verified against this checkout, report that entry. For each whose native access could not be verified, report the path to its instructions in this checkout. If discovery requires a restart, explain how to resume and verify it in the new session. Include this result with the workspace checks. The next agent then selects the skill as `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill` directs.

#### A Discovery Path

Discovery settings stay outside version control, as `specs/methodology/scope/agent-agnostic.md § Agent Agnostic` has them stay. What becomes of a path one needs is decided by Git's own answers:
- **Tracked?** Whether Git already tracks the path.
- **Ignored?** Whether Git ignores the path, as `git check-ignore` reports.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Tracked?, Ignored?

| Tracked? | Ignored? | What Becomes of the Path |
|---|---|---|
| true | - | not used: the conflict is reported, and the skill instructions are used directly |
| false | false | used once an exact path entry in the checkout's local exclude file has Git ignore it, verified with `git check-ignore` |
| false | true | used |

### Add the section to the root instructions

A project's root `AGENTS.md` holds the section `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File` has Spec of Record add. Where the project lacks the section, write it as that rule gives it, show it to the user and ask before adding it. Take in the user's answer as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, and act as `§ Workflow § Add the section to the root instructions § The Section Added` decides.

#### The Section Added

What becomes of the section is decided by the answers to the questions:
- **A root `AGENTS.md`?** Whether the project has a root `AGENTS.md`.
- **Holds the section?** Whether that file holds the section.
- **The user agrees?** Whether the user agrees to the section being added.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A root `AGENTS.md`?, Holds the section?, The user agrees?

| A root `AGENTS.md`? | Holds the section? | The user agrees? | The Section |
|---|---|---|---|
| true | true | - | left as it stands |
| true | false | true | added at the end of the file, with nothing else there changed |
| true | false | false | reported as still to add |
| false | - | true | written to a new root `AGENTS.md` holding it alone |
| false | - | false | reported as still to add |

### Select the environment

Take in what each command of this step reports, each refusal, and each answer the user gives, as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

Use one private toolchain per user and native platform. Windows checkouts share the Windows installation. WSL uses its own Linux installation. Leave the host and application environments, executable links, PATH, registry and project files intact. Two flags hold to both rules. `--launch-runtime` selects the one toolchain in the user's own folder for the platform. `--update-runtime` installs into that folder alone, with no executable link and no registry entry.

Both also check the toolchain against the package series in `specs/methodology/external-references.md § External References`. A pass establishes dependency compatibility only. The checkout has no Spec of Record release identifier.

Start with the checkout root as the working directory. In a fresh shell, use the absolute paths of the private uv executable and the private managed Python this section installs. An explicit setup or update requires the user's agreement. Before obtaining uv, or running an update, tell the user what will be installed and where, and ask.

**Obtain uv.** For initial setup obtain from Astral the native archive of the uv release that `specs/methodology/external-references.md § External References [Name: uv]` names in its URL. Verify its SHA-256 against the published release digest before extraction, and stop on any mismatch. Put its executable in a user-only directory outside the checkout.

**Install the bootstrap Python.** Use a private bootstrap directory under that user-only directory. Set `UV_PYTHON_INSTALL_DIR` to its absolute path only for this step's uv processes. No installed Python is needed. In both commands, `<series>` is the Version of `specs/methodology/external-references.md § External References [Name: Python]`. On Windows run `<uv> --no-config python install <series> --no-bin --no-registry`. Elsewhere omit `--no-registry`. Run `<uv> --no-config --offline python find --managed-python --no-project <series>` with that directory to obtain the absolute bootstrap interpreter path, written as `<bootstrap>` in this section's commands.

**Install or update the private environment.** For the initial installation or an agreed update run `<bootstrap> -E -s -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --update-runtime <uv>`. A successful update publishes the checked interpreter and packages together. Existing processes retain their original installation. Stop a failed update and report the error. A missing or incompatible package never triggers a silent update. Other roots check their own requirements before their next launch.

**Launch every other command.** For every subsequent command replace the leading `python` with `<bootstrap> -E -s -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --launch-runtime`, using the checkout's absolute script path when working outside it. With no arguments this prints the selected interpreter after verification. For an incompatible checkout report the conflicting series and offer an explicit coordinated update or a compatible checkout.

**Choose a new project's grammars.** Select a grammar with `python -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --add-language go`. Repeat the option for more names. Use `--remove-language go` to withdraw only the manual choice. Run the same command with `--prepare-languages` to download the project's selected grammars after agreement. The private cache is shared by compatible roots. Each checkout retains its own selection outside the search index. A missing grammar limits the affected operations until prepared.

### Check the workspace

Check the workspace with `--check-workspace`, run by the selected Python:

```text
python -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --check-workspace
```

It reports its executable, actual Git version, a local Mermaid render, search dependencies, offline search result and required test collection. It looks for no uv, and does not check that its Python is the private one. `§ Workflow § Select the environment` provides both. On Windows it also writes, closes and reopens a long path in this workspace. Collection uses separate scratch so a previous test report remains available. The required test runner is the release adopted by `specs/methodology/external-references.md § External References [Name: pytest]`.

Take in what it reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Where it reports the search model's files missing, act as `§ Workflow § Check the workspace § A Missing Model` decides. The model is installed from the checkout root with the selected Python:

```text
python -B .ai/skills/search-spec-of-record-scope/scripts/search-spec-of-record-scope.py --install-model
```

After an installation, rerun `--check-workspace` with the same interpreter to verify an offline search. If the installation fails, take in its diagnostic the same way and include it in the repair options.

#### A Missing Model

What becomes of missing model files is decided by what the user asked for and by what the check found:
- **Asked to prepare?** Whether the request is to prepare the workspace, and not only to check it.
- **Search dependencies passed?** Whether the check passed the search packages the model runs on.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Asked to prepare?, Search dependencies passed?

| Asked to prepare? | Search dependencies passed? | The Missing Model |
|---|---|---|
| true | true | installed |
| true | false | installed once the search dependencies are repaired and pass |
| false | - | reported with its install command |

### Offer to install or repair

Take in what the check reported as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Show what failed, which interpreter or machine setting is affected, and any checks that were blocked. Offer to perform the missing installs or repairs, and let the user choose how, by `§ Workflow § Offer to install or repair § The User's Choice of Repair`. Take in the user's answer as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Reuse the existing model files and repair packages through the private update in `§ Workflow § Select the environment`. If Git is missing, offer the host's Git installer or package manager and verify that a fresh test process can find it.

On Windows, a failed long-path probe with disabled policy can require administrator access. Explain that enabling `LongPathsEnabled` changes a machine-wide setting for long-path-aware applications. Offer that change by `§ Workflow § Offer to install or repair § The User's Choice of Repair` too. Obtain the user's explicit choice before elevation. The change's command runs in an administrator PowerShell session:

```powershell
New-ItemProperty -LiteralPath 'HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem' -Name LongPathsEnabled -PropertyType DWord -Value 1 -Force
```

A managed device may require IT to apply policy. When policy is already enabled, use the reported filesystem or runtime error to diagnose the failure.

Rerun `--check-workspace` in a fresh Python process after a change. Report readiness only when it passes. The report identifies the checkout, the shell on the host and the Python executable used for the check.

#### The User's Choice of Repair

What becomes of a repair is the user's to choose. A repair's command that Python runs names the selected executable by its actual path.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The user chooses \
**Input Values:**
  - The user chooses: "agent installation", "manual instructions", "deferral"

| The user chooses | The Repair |
|---|---|
| "agent installation" | made by you, running the agreed commands |
| "manual instructions" | made by the user, given the same commands and how to resume |
| "deferral" | left outstanding, and reported as an action still to take |

## Why the checks run in the selected workspace

A version check verifies the interpreter alone. What a later step needs can still fail in this workspace, under this Python. So the workspace check tries there each thing `§ Workflow § Check the workspace` has it report. See example `§ Why the checks run in the selected workspace § Example of a Windows workspace that cannot reopen a result`.

### Example of a Windows workspace that cannot reopen a result

#### Example Introductions

**Records:**
  - **Name:** windows-result-readback \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The selected Python process can create and reopen the required result path. \
    **Warning Sign:** Directory creation succeeds while the result readback fails. \
    **Consequence:** The search result is unavailable to the next step despite a successful version check.

#### Specimen

The selected Python process creates the parent directory, then fails to reopen the 267-character result path.
