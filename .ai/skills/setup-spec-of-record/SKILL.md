---
name: setup-spec-of-record
description: Prepare or repair a Spec of Record workspace for local search and the required tests. Use for first-time workspace setup, missing prerequisites, or Windows long-path setup.
---

# Set up a Spec of Record workspace

## Workflow

### Select the environment

Work from the checkout the user wants to prepare. Find an installed Python 3 interpreter and check its executable path and version. On Windows the Python launcher can list installed interpreters with `py -0p`. Use Python 3.10 or later. If no suitable interpreter exists, offer to install a supported Python for the user or provide instructions for their operating system. Let them choose. Resume with the selected executable once it is available.

### Check the workspace

Run the following with the selected Python. The command reports its executable, actual Git version, search dependencies, offline search result and required test collection. On Windows it also writes, closes and reopens a long path in this workspace. Collection uses separate scratch so a previous test report remains available. The required test runner is the release adopted by `specs/methodology/external-references.md § External References [Name: pytest]`.

```text
python -B .ai/skills/setup-spec-of-record/scripts/setup-spec-of-record.py --check-workspace
```

### Offer to install or repair

Show what failed, which interpreter or machine setting is affected, and any checks that were blocked. Offer to perform the missing installs or repairs. Let the user choose agent installation, manual instructions or deferral. For an accepted repair, perform the agreed commands using the selected executable. For a manual repair, give the same commands with that executable’s actual path, and tell the user how to resume. Reuse working packages and model files. When system Python is managed or unwritable, offer a writable virtual environment and rerun the whole check with its interpreter. If Git is missing, offer the host’s Git installer or package manager and verify that a fresh test process can find it.

On Windows, a failed long-path probe with disabled policy can require administrator access. Explain that enabling `LongPathsEnabled` changes a machine-wide setting for long-path-aware applications. Offer to make that change, let the user do it, or defer it. Obtain their explicit choice before elevation. For an authorized change, use an administrator PowerShell session:

```powershell
New-ItemProperty -LiteralPath 'HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem' -Name LongPathsEnabled -PropertyType DWord -Value 1 -Force
```

A managed device may require IT to apply policy. When policy is already enabled, use the reported filesystem or runtime error to diagnose the failure. Rerun `--check-workspace` in a fresh Python process after a change. Report readiness only when it passes. When the user defers, report the outstanding action.

## Why the checks run in the selected workspace

An audited Windows checkout could create a parent directory but failed to reopen a 267-character path beneath it. The working files and the kept tests' folders stand deep beneath `.ai/tmp/`, the file a search's caller names in a design's work among them, and a version check alone could not reveal the failure. Likewise, finding a model file does not demonstrate offline inference, and collecting tests does not establish whether their process can invoke Git. The workspace check exercises each capability separately.
