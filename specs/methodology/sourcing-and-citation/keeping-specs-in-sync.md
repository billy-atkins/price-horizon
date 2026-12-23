## Keeping Specs in Sync

A change reaches more than the facts it edits. It reaches each materialized view restating them, and the counterpart drawing their subject from the other perspective. Each place a change reaches is checked for a matching update. None of these keeps itself current. This section's children say what each kind is kept in sync with.

### Materialized Views

A materialized view ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is never a second home. It is kept in sync with its sources, the homes of what it restates. Each kind of view, with its sources:

**Reference Key:** View \
**Required:** Sources, Kept Current

| View | Sources | Kept Current |
|---|---|---|
| a directory's own `architecture.md` | the files in its directory and in every directory beneath it, and what [`specs/methodology/spec-placement/index-architecture-detail.md § What an Overview Describes`](/specs/methodology/spec-placement/index-architecture-detail.md#what-an-overview-describes) names beyond it ([`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail)) | everything the file restates of its sources, in its prose, its citations and its mapping tables. Everything it connects among them is kept in sync too. |
| a directory's `index.md` row | the file or subdirectory the row describes, a subdirectory by its own `index.md` | the row's description, with its source as it stands ([`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail)) |
| the audit skill's view of its checks, the table in its section on the audits | the table of [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks) and the table of [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) | the whole table. The script writes it by `--write-checks-view` and reports where it differs from its sources ([`§ Keeping Specs in Sync § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]`](#script-checks)). |
| a diagram, wherever it sits | the sections and records its Sources list names, its sources being explicit | the diagram. Each source names the diagram back ([`specs/methodology/modeling-constructs.md § Diagrams`](/specs/methodology/modeling-constructs.md#diagrams)). |

#### Script Checks

**Records:**
  - **Name:** audit-skill-holds-its-checks-view \
    **Tests:** the table the audit skill holds in its section on the audits, its view of its checks, equals the one the script writes from the view's sources, as [`§ Keeping Specs in Sync § Materialized Views`](#materialized-views) gives them \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

### Product and Technical Counterparts

A product spec and its technical counterpart are two drawings of one subject, each from its own perspective ([`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical)). Neither is a summary of the other. Each names the other. They are kept aligned.
