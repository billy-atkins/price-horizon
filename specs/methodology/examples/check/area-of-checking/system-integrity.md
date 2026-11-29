## System Integrity

### Example of finding tracked scratch files

#### Example Introductions

**Records:**
  - **Name:** system-integrity \
    **Purpose:** Example to follow \
    **Expected Behavior:** Scratch paths are ignored and the current repository snapshot contains no tracked scratch files.

#### Worked Example

A rule keeping a methodology's bounds, in a methodology the example invents, with the script check holding the project to it standing under it, written whole as a file would hold it:

```markdown
## Scratch Files Stay Local

The current index contains no path from the scratch directory, and the directory is ignored for ordinary adds. The check reports the current checkout and index.

### Script Checks

**Records:**
  - **Name:** scratch-directory-ignored \
    **Tests:** the directory is ignored by the effective Git rules and the index contains no scratch path, as the Scratch Files Stay Local rule has it \
    **Reads:**
      - `other`

    **Carried Out By:**
      - `.ai/skills/check-depot-files/` `--check-scratch-ignored`
```

The unit reads the repository index and the effective ignore rules. `git ls-files -z -- scratch/` lists tracked paths under the directory, including names containing newlines. `git check-ignore --no-index -q -- scratch/` tests the directory even if a scratch file is tracked. Exit status 1 means the directory is not ignored. A Git error stops the check.

The unit of the invented skill's script carrying the check out:

```python
# @canon-spec specs/methodology/depot-scope.md § Scratch Files Stay Local § Script Checks [Name: scratch-directory-ignored]
def scratch_findings(root):
    if not ignored_directory(root, SCRATCH):
        yield ".gitignore", 0, "scratch directory is not ignored"
    for path in tracked_paths_under(root, SCRATCH):
        yield path, 0, "scratch file is tracked"
```

The rule guards what version control holds, so its check falls in system integrity, as [`specs/methodology/checks.md § The Areas of Checking`](/specs/methodology/checks.md#the-areas-of-checking) has the area. The check is linked by the rule it keeps, and stands under it. It reads Git’s effective ignore rules and the paths currently tracked in the index. A scratch file already in the index is a finding even if the ignore rule matches it. The unit carrying it out cites its record.
