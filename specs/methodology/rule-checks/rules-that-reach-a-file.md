## The Rules That Reach a File

**Rule.** [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File`](/specs/methodology/scope/what-spec-of-record-governs.md#the-rules-that-reach-a-file)

### Script Checks

**Records:**
  - **Name:** added-section-stands \
    **Tests:** the project's root `AGENTS.md` holds the section Spec of Record adds to it, under the title the governing section gives it. A project with no root `AGENTS.md` is not reported \
    **Reads:**
      - `other`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`
