---
name: setup-spec-of-record
description: Check access to project skills and prepare or repair a Spec of Record workspace for local diagram rendering, offline search and the required tests. Use for first-time workspace setup, missing prerequisites, or Windows long-path setup.
---

# Set up a Spec of Record workspace

## Workspace prerequisites

- Private Python 3.11, uv and Git.
- Node.js and npm for `@mermaid-js/mermaid-cli`, whose `mmdc` executable renders a local PNG.
- The Python search packages `fastembed`, `sqlite-vec`, `tree-sitter`, `tree-sitter-language-pack`, `markdown-it-py` and `uniseg`, plus the SQLite capabilities and local model listed by `python -B .ai/skills/search-spec-of-record-scope/scripts/search-spec-of-record-scope.py --check-requirements`.
- pytest for required test collection.

Each package's Version in `specs/methodology/external-references.md § External References` gives its required major.minor release series. The launcher reports each missing or incompatible dependency and its required series. Use the coordinated update in `§ Workflow § Select the environment` for repairs.

## Workflow

### Check access to the project skills

Check whether the current agent lists the skills in `specs/methodology/skills/registered-skills.md § Registered Skills`. Check the source of each discovered skill against this checkout, resolving any directory link. If native discovery is available and a skill is missing or comes from another checkout, identify the project-local files or links the agent needs. Preserve existing user configuration and report any conflict that needs the user's decision.

Before creating a discovery file or link in a Git checkout, verify that its path is untracked and ignored, as `specs/methodology/scope/agent-agnostic.md § Agent Agnostic` requires. For an untracked path that Git would include, add an exact path entry to the checkout's local exclude file and verify it with `git check-ignore`. If the required path is already tracked, report the conflict and use the skill instructions directly. Create the discovery files or links once their paths are ready.

For each registered skill whose native entry you verified against this checkout, report that entry. For each whose native access could not be verified, report the path to its instructions in this checkout. If discovery requires a restart, explain how to resume and verify it in the new session. Include this result with the workspace checks. The next agent then selects the skill as `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill` directs.

### Select the environment

Use one private toolchain per user and native platform. Windows checkouts share the Windows installation. WSL uses its own Linux installation. Leave the host and application environments, executable links, PATH, registry and project files intact. Use the package series in `specs/methodology/external-references.md § External References`. Passing those checks establishes dependency compatibility only. The checkout has no Spec of Record release identifier.

Start with the checkout root as the working directory. In a fresh shell, use the absolute path to the private uv executable and the private managed Python below. An explicit setup or update requires the user's agreement. For initial setup obtain the native uv 0.13.10 release archive from Astral, verify its SHA-256 against the published release digest before extraction and put its executable in a user-only directory outside the checkout. Stop on any mismatch. Use a private bootstrap directory under that directory. Set `UV_PYTHON_INSTALL_DIR` to its absolute path only for the following uv processes. No installed Python is needed.
- On Windows run `<uv> --no-config python install 3.11 --no-bin --no-registry`. Elsewhere omit `--no-registry`. Run `<uv> --no-config --offline python find --managed-python --no-project 3.11` with that directory to obtain the absolute bootstrap interpreter path, written as `<bootstrap>` below.
- For the initial installation or an agreed update run `<bootstrap> -E -s -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --runtime --update <uv>`. A successful update publishes the checked interpreter and packages together. Existing processes retain their original installation. Stop a failed update and report the error. A missing or incompatible package never triggers a silent update. Other roots check their own requirements before their next launch.
- For every subsequent command replace the leading `python` with `<bootstrap> -E -s -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --runtime`, using the checkout's absolute script path when working outside it. With no arguments this prints the selected interpreter after verification. For an incompatible checkout report the conflicting series and offer an explicit coordinated update or a compatible checkout.
- For a new project select a grammar with `python -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --add-language go`. Repeat the option for more names. Use `--remove-language go` to withdraw only the manual choice. Run the same command with `--prepare-languages` to download the project's selected grammars after agreement. The private cache is shared by compatible roots. Each checkout retains its own selection outside the search index. A missing grammar limits the affected operations until prepared.

### Check the workspace

Run the following with the selected Python to verify `§ Workspace prerequisites`. The command reports its executable, actual Git version, a local Mermaid render, search dependencies, offline search result and required test collection. On Windows it also writes, closes and reopens a long path in this workspace. Collection uses separate scratch so a previous test report remains available. The required test runner is the release adopted by `specs/methodology/external-references.md § External References [Name: pytest]`.

```text
python -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --check-workspace
```

When preparing the workspace, if the check reports missing model files and the search dependencies passed, install the model from the checkout root with the selected Python:

```text
python -B .ai/skills/search-spec-of-record-scope/scripts/search-spec-of-record-scope.py --install-model
```

Rerun `--check-workspace` with the same interpreter to verify an offline search. For a check-only request, report the missing model and its install command. If installation fails, include its diagnostic in the repair options.

### Offer to install or repair

Show what failed, which interpreter or machine setting is affected, and any checks that were blocked. Offer to perform the missing installs or repairs. Let the user choose agent installation, manual instructions or deferral. For an accepted repair, perform the agreed commands using the selected executable. For a manual repair, give the same commands with that executable's actual path, and tell the user how to resume. Reuse the existing model files and repair packages through the private update in `§ Workflow § Select the environment`. If Git is missing, offer the host's Git installer or package manager and verify that a fresh test process can find it.

On Windows, a failed long-path probe with disabled policy can require administrator access. Explain that enabling `LongPathsEnabled` changes a machine-wide setting for long-path-aware applications. Offer to make that change, let the user do it, or defer it. Obtain their explicit choice before elevation. For an authorized change, use an administrator PowerShell session:

```powershell
New-ItemProperty -LiteralPath 'HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem' -Name LongPathsEnabled -PropertyType DWord -Value 1 -Force
```

A managed device may require IT to apply policy. When policy is already enabled, use the reported filesystem or runtime error to diagnose the failure. Rerun `--check-workspace` in a fresh Python process after a change. Report readiness only when it passes. The report identifies the checkout, the shell on the host and the Python executable used for the check. When the user defers, report the outstanding action.

## Why the checks run in the selected workspace

A version check verifies the interpreter. The workspace check also tests result-file readback, offline inference and Git availability in the test process. See example `§ Why the checks run in the selected workspace § Example of a Windows workspace that cannot reopen a result`.

### Example of a Windows workspace that cannot reopen a result

#### Example Introductions

**Records:**
  - **Name:** windows-result-readback \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The selected Python process can create and reopen the required result path. \
    **Warning Sign:** Directory creation succeeds while the result readback fails. \
    **Consequence:** The search result is unavailable to the next step despite a successful version check.

#### Specimen

The audited checkout creates the parent directory, then fails when reopening the 267-character result path.
