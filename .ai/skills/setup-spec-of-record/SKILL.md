---
name: setup-spec-of-record
description: Check access to project skills and prepare or repair a Spec of Record workspace for local diagram rendering, offline search and the required tests. Use for first-time workspace setup, missing prerequisites, or Windows long-path setup.
---

# Set up a Spec of Record workspace

## Workspace prerequisites

- Python 3.10 or later and Git.
- Node.js and npm for `@mermaid-js/mermaid-cli`, whose `mmdc` executable renders a local PNG.
- The Python search packages `fastembed`, `sqlite-vec`, `tree-sitter`, `tree-sitter-typescript`, `tree-sitter-c-sharp`, `markdown-it-py` and `uniseg`, plus the SQLite capabilities and local model listed by `python -B .ai/skills/search-spec-of-record-scope/scripts/search-spec-of-record-scope.py --check-requirements`.
- pytest for required test collection.

Each package's Version in [`specs/methodology/external-references.md § External References`](/specs/methodology/external-references.md#external-references) gives its required major.minor release series. The workspace check reports the installed version and gives a series-constrained install command when repair is needed.

## Workflow

### Check access to the project skills

Check whether the current agent lists the skills in `specs/methodology/skills/registered-skills.md § Registered Skills`. Check the source of each discovered skill against this checkout, resolving any directory link. If native discovery is available and a skill is missing or comes from another checkout, identify the project-local files or links the agent needs. Preserve existing user configuration and report any conflict that needs the user's decision.

Before creating a discovery file or link in a Git checkout, verify that its path is untracked and ignored, as `specs/methodology/scope/agent-agnostic.md § Agent Agnostic` requires. For an untracked path that Git would include, add an exact path entry to the checkout’s local exclude file and verify it with `git check-ignore`. If the required path is already tracked, report the conflict and use the skill instructions directly. Create the discovery files or links once their paths are ready.

Verify native access from the registered skills’ source locations in the agent's skill list. If the agent shows names alone, report that their source is unverified and open this checkout's instructions directly. If discovery requires a restart, tell the user how to resume and verify it in the new session. Where native discovery is unavailable, open the registered instructions directly and explain how to invoke them by path. Report which access you verified and any remaining action alongside the workspace checks.

### Select the environment

Run interpreter discovery and the workspace check in the environment the user is preparing. When preparing the host machine from a sandbox, use the host shell and interpreter. Confirm any failure observed in the sandbox on the host before proposing a repair.

Work from the checkout the user wants to prepare. Find an installed Python 3 interpreter and check its executable path and version. On Windows the Python launcher can list installed interpreters with `py -0p`. Use Python 3.10 or later. If no suitable interpreter exists, offer to install a supported Python for the user or provide instructions for their operating system. Let them choose. Resume with the selected executable once it is available.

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

Show what failed, which interpreter or machine setting is affected, and any checks that were blocked. Offer to perform the missing installs or repairs. Let the user choose agent installation, manual instructions or deferral. For an accepted repair, perform the agreed commands using the selected executable. For a manual repair, give the same commands with that executable’s actual path, and tell the user how to resume. Reuse working packages and model files. When system Python is managed or unwritable, offer a writable virtual environment and rerun the whole check with its interpreter. If Git is missing, offer the host’s Git installer or package manager and verify that a fresh test process can find it.

On Windows, a failed long-path probe with disabled policy can require administrator access. Explain that enabling `LongPathsEnabled` changes a machine-wide setting for long-path-aware applications. Offer to make that change, let the user do it, or defer it. Obtain their explicit choice before elevation. For an authorized change, use an administrator PowerShell session:

```powershell
New-ItemProperty -LiteralPath 'HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem' -Name LongPathsEnabled -PropertyType DWord -Value 1 -Force
```

A managed device may require IT to apply policy. When policy is already enabled, use the reported filesystem or runtime error to diagnose the failure. Rerun `--check-workspace` in a fresh Python process after a change. Report readiness only when it passes. When the user defers, report the outstanding action.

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
