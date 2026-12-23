# Spec of Record: Spec Placement

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `product-or-technical.md` | Which spec a fact belongs in, product or technical, the test deciding it, how a fact needing both is stated on each side, how a construct renders on each, and what becomes of a promise no mechanism can make true |
| `personas.md` | The persona each kind of writing is written as, the agent instructions, the skills and any other writing given no persona, the methodology owner, the product owner and the software engineer each described, a design's adversarial and post-apply reviews framed as the same persona, and the decisions a persona leaves to the user |
| `index-architecture-detail.md` | Which altitude content belongs at, a directory's index, its main file held only where it has content to hold, its overview held only where its shape is worth describing as a whole, or its detail, and how an overview stands on its own, holds no detail of its own and describes what lies beyond its directory |
| `where-a-file-goes.md` | Which file content goes in: each directory's `index.md` and the order it lists in, a directory's `main.md` made when its content first needs it, the main file of [`specs/`](/specs) beside the entry point, when a subject area earns a subfolder, a file of its own for each file unit, when content takes a file of its own, what a file unit cites and where it is cited, a document of several file units laid out as a folder, and how a file or folder is named |
| `kebab-case-conversion.md` | The one conversion writing a name in kebab-case wherever the canon asks one |
| `naming-a-capability-domain.md` | How product content's capability domain is named, which file new product content goes in, a new domain's name and its place in the product specs' `architecture.md` among them, and the traps before a new product file |
| `naming-the-technical-files-behind-a-capability.md` | How a product file names the technical files that build it in its `technical-specs` front matter: the list's form and order, its states, its one direction, how it differs from an `index.md`, reading and writing it, and a named file citing nothing back |
| `product-module.md` | What a product module is and holds, what a change to its code reads, its own specs and what no module owns, what leaves a gap in the specs, the project structure the technical specs hold, how the engineer establishes it and what it describes, and when a gap is raised before a module's code is designed |
| `technical-stack.md` | What the technical stack holds: the one stack document, its table of the system's parts with their code roots, and its table of the technologies the parts rely on in every environment, each with its version |
| `environments.md` | What the environments document holds: a section for each environment stating only what differs from the stack, what each environment owes by its kind, its tools and its tasks, the tasks the agent writing code runs, and the gap in the specs where a local environment lacks one of them |
| `design-decision.md` | Which standing choices earn a Design Decision, what the spec explains on its own, where the decision is recorded and cited, what its name and rationale hold, and when to update or remove it |
| `open-question.md` | Where and in what form an open question is recorded, the text relying on its provisional answer citing it, a spec of a system that exists stating the system as built, and how an open question is settled |
