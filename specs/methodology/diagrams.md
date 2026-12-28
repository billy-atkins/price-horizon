## Diagrams

A diagram is a materialized view of a fact, as [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views) has one. A database's materialized view stores a query's result in the same way. Where a diagram and its sources disagree, the diagram is wrong. A diagram is for a human reader, technical or not, who wants the shape of something before deciding whether to read the mechanism behind it. An agent reads the construct behind a diagram with ease. Many human readers do not. Nothing tells an author which reader will arrive. An agent benefits as well.

**When one earns its place.** A diagram is added only where it shows its reader something the prose cannot. Whoever edits its sources keeps it in sync from then on, a cost no other diagram is worth. A diagram that mostly redraws what other diagrams already show does not earn its place.

**Where it goes.** A diagram goes wherever it helps its reader most: beside the main section it renders, or above all the sections it renders, as an overview's diagram sits above its detail files. Where it goes is a judgment about the reader. Its form is not.

**Form, wherever it goes.** A diagram has a heading of its own, directly followed by the diagram, then the diagram's fields, a block of fields ([`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields)). The fields, in their order, in a table of fields ([`specs/methodology/modeling-constructs.md § Constructs § Construct`](/specs/methodology/modeling-constructs.md#construct)):

| Field | Required | Default Value | Values | Holds |
|---|---|---|---|---|
| Caption | true | | text | what the diagram shows, in prose |
| Sources | true | | text | a list, a citation of the home of each fact the diagram draws |

Nothing else is in the diagram's section. Its shape is the same wherever it appears, as a Decision Table's is. The caption carries no citation. So every citation the diagram rests on has one place. The Sources field's items are sorted in plain character order. So the order is mechanical and a script can check it. That order places same-file citations after cross-file ones. A diagram is authored as a Mermaid flowchart ([`specs/methodology/external-references.md § External References [Name: Mermaid]`](/specs/methodology/external-references.md#external-references)). It is checked in as source rather than as an image. So it renders in plain text and diffs like everything else here. It is a flowchart even where a state diagram or sequence notation would be the more formal rendering. One grammar across every diagram in this project, boxes and arrows, is worth more to the readers diagrams exist for than notational precision on any single one. Drawing, rendering or changing a diagram follows [`.ai/skills/author-mermaid-diagram/`](/.ai/skills/author-mermaid-diagram). Checking a diagram against its sources and its host file follows [`specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`](/specs/methodology/semantic-check-methods/diagram-currency.md#diagram-currency).

**The layout engine.** A diagram's source names its layout engine in the front matter Mermaid reads. A preview extension, a hosted renderer and a local command line can each pick a different engine for a diagram naming none. The picture its author checked is then not the one another reader sees.

**The styles.** A `classDef` statement stands before every `class` statement naming its class. Mermaid takes either order. A reader of the source then meets each style before its use.

**What it may show.** A diagram shows only what its host file's content already names. That content is the prose and the tables of the one file holding the diagram. Where a document is laid out as a folder, its other files are not the host file. What stands behind a diagram is often far more granular, such as a State Machine's every state or an Algorithm's every step. That granularity stays where it is. Check each label against the host file before adding or editing a diagram. [`§ Diagrams § What Becomes of a Label`](#what-becomes-of-a-label) decides what becomes of each. The bound falls on the diagram and not on a table beside it. A table can carry a citation in every cell and stays checkable however specific it gets. A rendering that descended into detail its host never states would show a reader things the text around it never explains.

**Relationships, and no list.** A diagram shows relationships. A group of nodes with no edges between them has none to show, so it is a list. A list is drawn as one node whose label names its members. Drawn as a box each, the members take the weight of a structure and crowd out the parts that have one.

**Its main path.** A reader with no technical background can trace a diagram's main path without a legend.

**The diagrams of a document set.** The diagrams of one document set, such as the technical specs, are read as a family. A convention that shifts between them misleads a reader who has just learned it. Across a set's diagrams:
- one relationship is drawn one way;
- one color has one meaning;
- one thing has one name;
- one kind of node has one shape.

Where a diagram added or changed disagrees with another of its set, the change brings both to one convention. The convention kept is the one that matches what the prose claims.

**A diagram and its sources.**
- **The diagram's sources.** Each box, each arrow and each label on either is a fact the diagram draws. The home of a fact may be in the same file or another. Each is cited at that fact's single home ([`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact)), at the most specific section or record whose own text states it: a child section rather than its parent where the child states it. It is never cited at a test scenario. A box naming a grouping draws the grouping, not its members, unless the diagram names them too. A summary restating a fact, an overview's included, is not a source. It is a materialized view of that home, as the diagram is. A section stating something found nowhere else, as an overview's connecting prose can, is a source. It is that fact's home. Together the citations are as specific as they can be without leaving out anything the diagram uses. The list lets a reader go deeper. Nothing on the picture can carry a citation of its own, so the list is the way from the picture to the checkable detail. The more specific each citation, the less a reader wades through to find what a box stands for. The list also lets the diagram be checked: an agent confirming that the picture represents its sources correctly reads only what the diagram draws on.
- **The reference back.** Every listed section refers to the diagram's heading in its own text, not in a section nested inside it, in a sentence such as "`<the diagram's heading>` renders this." A record section, or a record, listed among a diagram's Sources refers to the diagram in the record section's `**Diagrams:**` field instead ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). The reference back keeps the diagram in sync. Whoever edits a source is the reader who must re-check the diagram, and the reference in the source names the diagram to them.

A section may be listed only where it may refer to the diagram's file and be cited by it, per [`specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed`](/specs/methodology/sourcing-and-citation/which-references-are-allowed.md#which-references-are-allowed). So a diagram draws a fact only from a section able to name it back. A technical diagram draws a product fact from the technical section stating how the fact is made true, never from the product file.

A diagram's heading is an ordinary heading, referred to like any other, per [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference). A file that [`specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed`](/specs/methodology/sourcing-and-citation/which-references-are-allowed.md#which-references-are-allowed) lets refer to the diagram's file may refer to the heading, to point a reader at the diagram. A citation asserting something is true names the prose or construct the diagram renders, never the rendering.

### What Becomes of a Label

A label is each name, step or distinction the diagram would draw. What becomes of one is decided by its answers to the questions:
- **Stated by the host file?** Whether the host file's content already states it.
- **At the host file's altitude?** Whether it belongs at the altitude the host file is written at ([`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail)). The answer is a judgment about whether the host file is complete.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Stated by the host file?, At the host file's altitude?

| Stated by the host file? | At the host file's altitude? | The Label |
|---|---|---|
| true | - | may be drawn |
| false | true | stated in the host file first, and only then drawn |
| false | false | collapsed out of the diagram |
