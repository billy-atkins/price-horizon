## The Shape of the Specifications

The specifications are layered, each layer describing a different kind of thing, the methodology above the application, its rules reaching the application's specs, and the product above the technical. What each overview describes beyond its directory is set in [`specs/methodology/spec-placement/index-architecture-detail.md § What an Overview Describes`](/specs/methodology/spec-placement/index-architecture-detail.md#what-an-overview-describes).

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

At the top of [`specs/`](/specs) sits [`specs/AGENTS.md`](/specs/AGENTS.md), Spec of Record's entry point. It holds:
- the constitutional principles, above every other rule of Spec of Record;
- that every design declares a scope bounding its change, and the skills every change and every check is sent to, each forking on whether the canon or the application specs are touched, and the skills designing, writing and checking code;
- where to find a rule mid-step;
- how what a change reaches is kept in sync with it.

The methodology holds the design, review and approval workflow, including who makes each check, how findings are settled and who decides each fix. See [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine`](/specs/methodology/design-workflow/design-refactor-refine.md#design-refactor-refine).

The entry point is agent instructions, and stands apart from the main file of [`specs/`](/specs), a spec holding what the core canon's specs share, held only where it has content to hold.

[`specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope`](/specs/methodology/scope/what-spec-of-record-governs.md#the-shape-of-the-scope) draws the whole scope, down to each methodology file or folder, and each directory's own `index.md` lists what it holds, so this tree names only the layers and the files that establish them. The methodology has its own overview, [`specs/methodology/architecture.md`](/specs/methodology/architecture.md), and the application one for each half, [`specs/application/product/architecture.md`](/specs/application/product/architecture.md) and [`specs/application/technical/architecture.md`](/specs/application/technical/architecture.md).

**[`specs/methodology/`](/specs/methodology).** The rules for writing a specification here, and for the code the specs govern, described in its own overview, [`specs/methodology/architecture.md`](/specs/methodology/architecture.md), with the skills carrying its rules out.

**[`specs/application/`](/specs/application).** The specification of the product itself, split by what a reader can rely on versus how it is made true. `product/` covers what a user or an integrating caller can experience, rely on, or build against, stated as a capability or a guarantee rather than as an implementation choice. `technical/` covers how each of those facts is actually made true: the algorithms, schemas, service boundaries, models, and infrastructure. A product spec and its technical counterpart are two drawings of one subject, each from its own perspective, kept aligned ([`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Product and Technical Counterparts`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#product-and-technical-counterparts)).
