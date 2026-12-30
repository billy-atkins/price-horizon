## Keeping Specs in Sync

A change reaches more than the facts it edits. It reaches each materialized view restating them, and the counterpart drawing their subject from the other perspective. Each place a change reaches is checked for a matching update. None of these keeps itself current. This section's children say what each kind is kept in sync with.

### Materialized Views

A materialized view ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) is never a second home. It is kept in sync with its sources, the homes of what it restates. Each kind of view, with its sources:

**Reference Key:** View \
**Required:** Sources, Kept Current

| View | Sources | Kept Current |
|---|---|---|
| a directory's own `architecture.md` | the files in its directory and in every directory beneath it, and what [`specs/methodology/spec-placement/index-architecture-detail.md § What an Overview Describes`](/specs/methodology/spec-placement/index-architecture-detail.md#what-an-overview-describes) names beyond it ([`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail)) | everything the file restates of its sources, in its prose, its references and its mapping tables. Everything it connects among them is kept in sync too. |
| a directory's `index.md` row | the file or subdirectory the row describes, a subdirectory by its own `index.md` | the row's description, with its source as it stands ([`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail)) |
| the audit skill's view of its checks, the table in its section on the audits | the table of [`specs/methodology/semantic-check-methods/specification-reading-checks.md § Specification Reading Checks`](/specs/methodology/semantic-check-methods/specification-reading-checks.md#specification-reading-checks) and the table of [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) | the whole table. The script writes it by `--write-checks-view` and reports where it differs from its sources ([`specs/methodology/rule-checks/materialized-views.md § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]`](/specs/methodology/rule-checks/materialized-views.md#script-checks)). |
| a diagram, wherever it sits | the sections and records its Sources list names, its sources being explicit | the diagram. Each source names the diagram back ([`specs/methodology/diagrams.md § Diagrams`](/specs/methodology/diagrams.md#diagrams)). |
| the Rule citation of a group of checks | the governing section’s Check Reference ([`specs/methodology/checks.md § Check`](/specs/methodology/checks.md#check)) | the coverage check compares the two addresses and reports a disagreement under [`specs/methodology/scope/rules-and-skills.md § Rules and Skills § What Covers a Section`](/specs/methodology/scope/rules-and-skills.md#what-covers-a-section) |

#### Check Reference

[`specs/methodology/rule-checks/materialized-views.md § Materialized Views`](/specs/methodology/rule-checks/materialized-views.md#materialized-views)

### Product and Technical Counterparts

A product spec and its technical counterpart are two drawings of one subject, as [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical) has them drawn. They are kept aligned.
