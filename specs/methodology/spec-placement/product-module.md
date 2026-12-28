## A Product Module

For a domain that decomposes into sub-parts, a product module is a folder directly under [`specs/application/product/`](/specs/application/product). For a domain that is one cohesive mechanism, it is a single document in that directory's root. Where that document holds more than one file unit, it is laid out as a folder named for it ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)). A module also holds each root file named in its domain's account in the product specs' `architecture.md`.

Before changing a module's code, the builder reads:
- the module's product specs;
- the technical files they name in their `technical-specs` front matter ([`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability)). A file only this module names is read whole. A file several modules name is read at the sections this module's code needs.

Whichever module it is, the builder also reads what no module owns:
- the product specs' own `index.md` and `architecture.md`, and any vision or overview of the product;
- each root file the product specs' `architecture.md` names as held by no domain;
- the technical specs' `architecture.md`;
- the repository's project structure ([`§ A Product Module § Project Structure`](#project-structure));
- the technical specs' stack, `stack.md` ([`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack));
- the technical specs' environments, `environments.md` ([`specs/methodology/spec-placement/environments.md § Environments`](/specs/methodology/spec-placement/environments.md#environments)).

Any other product file or folder that the product specs' `architecture.md` does not name is a gap in the specs. Technical content is a gap where no module's front matter reaches it and it is not among what no module owns. Each such gap is put right in the specs before code is written for it.

### Project Structure

The technical specs hold the engineer's chosen structure for the governed repository in `project-structure.md` at their root. To establish it, trace capabilities across the product modules to the technical specs that explain how they work. Locate the code projects and their tests within the roots the stack defines ([`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack)). For an existing repository, trace each capability to the current projects that carry it out. Where several arrangements satisfy the specs, the engineer chooses one by weighing how each would affect the capabilities.

For each capability, the reader can find the project or projects responsible for it and the tests that check it. Describe the boundaries that matter to implementation: which parts build together, which run together or start independently, and which ship together. Identify the contract where work passes between projects. For a dependency owned outside the repository, identify the contract the application relies on. Cite the specs that define those contracts. A single project can need only a short account of its location, responsibilities and tests.

Before designing a module's code, use the project structure to locate the work. A gap raised names the specs examined, the missing decision and the work that depends on it. The disposition depends on whether the structure spec exists and whether the requested work requires a technical decision the applied specs do not make:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Structure spec exists?, Required technical decision missing?

| Structure spec exists? | Required technical decision missing? | Disposition |
|---|---|---|
| false | - | Raise the missing structure spec as a gap. |
| true | true | Raise the missing decision as a gap. |
| true | false | Proceed. The builder may choose any local placement that preserves the specified boundaries. |
