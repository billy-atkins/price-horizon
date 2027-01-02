## The Shape of the Specifications

The specifications are layered. The methodology, named Spec of Record, stands above the application, and its rules reach the application's specs. Within the application, the product stands above the technical. The layers and the files that establish them:

```
specs/
├── AGENTS.md             the entry point to Spec of Record
├── index.md
├── architecture.md       this overview
├── methodology/          the rules for writing specs, and for the code the specs govern
│   ├── index.md
│   └── architecture.md
└── application/          the product being specified
    ├── index.md
    ├── product/
    └── technical/
```

Each directory's own `index.md` lists what the directory holds. [`specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope`](/specs/methodology/scope/what-spec-of-record-governs.md#the-shape-of-the-scope) draws the specifications down to each methodology file or folder, beside the skills, the tests of their scripts and the documentation. What each overview describes beyond its directory is set in [`specs/methodology/spec-placement/index-architecture-detail.md § What an Overview Describes`](/specs/methodology/spec-placement/index-architecture-detail.md#what-an-overview-describes).

**[`specs/AGENTS.md`](/specs/AGENTS.md).** Spec of Record's entry point. It is agent instructions, and no spec. It holds:
- the constitutional principles, above every other rule of Spec of Record;
- the skill each piece of work is sent to, whether the work changes a file or checks one;
- the rule that every design declares a Scope, which bounds its change;
- the rule that what a change reaches is kept in sync with it.

**[`specs/methodology/`](/specs/methodology).** The rules for writing a specification here, and for the code the specs govern. They include the workflow that takes a change through its design, its reviews and its approval: who makes each check, how findings are settled and who decides each fix ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine)). Work required by an approved plan stays with the design. An independent, narrowly scoped fix of low risk that decides nothing new and corrects none of the applied work may proceed as a direct edit with the user's approval ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Direct Edits`](/specs/methodology/design-workflow/design-refactor-refine.md#direct-edits)). Code that carries out or checks a spec takes no direct edit ([`specs/methodology/code.md § Changing Code § The Route of a Change`](/specs/methodology/code.md#the-route-of-a-change)). The methodology's overview, [`specs/methodology/architecture.md`](/specs/methodology/architecture.md), describes how its rules fit together, with the skills carrying them out.

**[`specs/application/`](/specs/application).** The application specs divide the subject between two directories.

**Reference Key:** Directory \
**Required:** Describes, Overview

| Directory | Describes | Overview |
|---|---|---|
| `product/` | What people and external systems can rely on, including recipients that never call the application. A visible detail belongs here only when it matters to a capability or guarantee. | [`specs/application/product/architecture.md`](/specs/application/product/architecture.md) |
| `technical/` | The algorithms, schemas, service boundaries, models and infrastructure behind those capabilities and guarantees. | [`specs/application/technical/architecture.md`](/specs/application/technical/architecture.md) |

A product spec and its technical counterpart are two drawings of one subject, each from its own perspective, kept aligned ([`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Product and Technical Counterparts`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#product-and-technical-counterparts)).
