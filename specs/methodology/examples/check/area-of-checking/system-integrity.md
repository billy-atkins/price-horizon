## System Integrity

### Example of finding tracked scratch files

#### Example Introductions

**Records:**
  - **Name:** system-integrity \
    **Purpose:** Example to follow \
    **Expected Behavior:** Scratch paths are ignored and the current repository snapshot contains no tracked scratch files.

#### Worked Example

The example invents a methodology with a rule that keeps the methodology's bounds. The script check that holds the project to the rule stands under it. The example is written whole, as a file would hold it:

```markdown
## Scratch Files Stay Local

The current index contains no path from the scratch directory. The directory is ignored for ordinary adds. The check reads the repository as it stands, never its past commits.

### Script Checks

**Records:**
  - **Name:** scratch-directory-ignored \
    **Tests:** the directory is ignored by the effective Git rules and the index contains no scratch path, as this section has it \
    **Reads:**
      - `spec-of-record`

    **Carried Out By:**
      - `.ai/skills/check-depot-files/` `--check-scratch-ignored`
```

The unit of the invented skill's script that carries out the check:

```python
# @canon-spec specs/methodology/depot-scope.md § Scratch Files Stay Local § Script Checks [Name: scratch-directory-ignored]
def scratch_findings(root):
    if not ignored_directory(root, SCRATCH):
        yield ".gitignore", 0, "scratch directory is not ignored"
    for path in tracked_paths_under(root, SCRATCH):
        yield path, 0, "scratch file is tracked"
```

The unit reads Git's effective ignore rules and the paths currently tracked in the index. `git check-ignore --no-index -q -- scratch/` tests the directory even if a scratch file is tracked. Exit status 1 means the directory is not ignored. `git ls-files -z -- scratch/` lists tracked paths under the directory, including names containing newlines. A scratch file already in the index is a finding even if an ignore rule matches it. A Git error stops the check.

The rule guards what version control holds. Its check falls in system integrity, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has the area. The check stands under the rule it keeps, and that place links the two. The rule binds the whole project, so the check's Reads names the scope at the tree's root. The script's unit cites the check's record.
