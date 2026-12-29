## Where a File Goes

**A directory's index.** Every directory has an `index.md`, which holds what [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) gives it. Give each other file and each immediate subdirectory one row linking its name to it and describing it. Leave a subdirectory's contents to its own index. Its rows stand in the order a reader takes them. That is the order an agent browsing the directory loads them in ([`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure)).

**Before adding a file.** Check the directory's `index.md` first. Prefer extending an existing spec over creating a new one that duplicates its content.

**When a subject earns its own file, and when a directory earns a subfolder.** A subject area here means a product capability domain on the product side, a service on the technical side, and the methodology. On the product side, a sub-part carries its own promise and its own scenarios. In the methodology, a sub-part states its own rules. A sub-part is a document. A facet inside a document is no sub-part, however many facets the subject area has. The methodology is one subject area, [`specs/methodology/`](/specs/methodology), whose documents are its sub-parts. A methodology document holding more than one file unit is therefore a document laid out as a folder, never a subfolder of documents. A cross-cutting subject area, one used by more than one other and owned by none, sits at the directory's root, never inside another's subfolder. The test is the same for each subject area, a cross-cutting one included:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Does the subject area decompose into sub-parts each a document of its own that is read and changed independently of the others? \
**Annotations:** Why

| Does the subject area decompose into sub-parts each a document of its own that is read and changed independently of the others? | Placement | Why |
|---|---|---|
| true | its own subfolder, each sub-part a document in it, laid out by the file-unit test | A folder of documents, one per sub-part, serves better than one document. Each file loads only when a step needs it ([`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure)). A change to one sub-part leaves the others' files untouched. Edits to separate files rarely meet in version control. A reader takes in one sub-part at a time, and work on the subject area reads the sub-parts it needs. An agent, like a person, reasons better over named, related files and the indexes linking them than over one long stretch of prose. |
| false | a loose document at the directory's root, laid out by the file-unit test | |

**A file unit's file.** This rule lays out the specs alone, the core canon's and the application's. The files of instructions to agents, each an `AGENTS.md` file, and the skills stand as they are. A file unit ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) takes a file named for it, whatever its size.

Choose the file units under [`§ Where a File Goes § When Content Takes a File of Its Own`](#when-content-takes-a-file-of-its-own).


**What a file unit cites.** A file unit depending on another cites that unit's own file, as [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact) has a rule cited where it applies. A file unit moved out of the text that held it no longer takes anything from that text by its position: a term, a scope, or what a reference points at. It states each such thing or cites it. A file unit standing on its own cites no parent.

**Where a file unit is referred to.** As a file unit leaves the text that held it, each step, index row or rule needing it refers to it. Each reference to the file unit is given its new path in the same pass. A place that reached it only by reading its host whole gains a reference to it. So no file unit is left reached by nothing.

**A document of several file units.** A document holding more than one file unit is a folder named for the document. It holds each file unit's file and its `index.md`. A file unit with file units of its own is a folder in turn. A document is cited through its file units' own files, never as a folder. The worked examples keep their own tree, by subject and topic ([`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure)).

**A file's or a folder's name.** A file or folder under [`specs/`](/specs) is named for its subject area's term for what it holds, never a description of it. Its name is that term in kebab-case ([`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion)), a leading article dropped first. See example [`§ Where a File Goes § Example of naming a directory for its subject`](#example-of-naming-a-directory-for-its-subject). A document laid out as a folder keeps the name its file had. The names `index.md` and `architecture.md` are their altitudes' ([`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail)), never a term's. A kind of file the canon names by a rule of its own keeps that rule.

**The same filename in more than one directory.** It is deliberate, as with `architecture.md` and `index.md`. How one particular file is named, and how a kind of file is, is as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) has it.

### When Content Takes a File of Its Own

A file should bring an agent the context the work needs. Treat content that stays together as headings in the same file, however long it grows. Ask these questions of the content:
- **Understood alone?** Can a reader typically understand the content without the surrounding text? In doubt, answer false.
- **Read alone?** Does a step have an agent read the content by itself? A reference to a part still has the agent read it with what holds it. In doubt, answer false.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Understood alone?, Read alone?

| Understood alone? | Read alone? | Placement |
|---|---|---|
| false | - | keep together |
| true | false | keep together |
| true | true | give the content its own file |

Content needed together, as aids to judgment and never a closed set:
- a family of sections defining one thing;
- content a human reads beside the text it serves, as a diagram is read beside its text;
- each part of a keyed construct's instance, a record or a row its key locates, read with that instance. The instance keeps its set or list of parts whole in one file;
- content another rule keeps inside the section it serves, as a capability's test scenarios are read with the capability they test ([`specs/methodology/acceptance-scenarios.md § Acceptance Scenarios`](/specs/methodology/acceptance-scenarios.md#acceptance-scenarios)).

### Example of naming a directory for its subject

#### Example Introductions

**Records:**
  - **Name:** naming-a-directory-for-its-subject \
    **Purpose:** Example to follow \
    **Expected Behavior:** Apply kebab-case to the subject term.

#### Specimen

The term `Shipping & Returns` gives the directory `shipping-and-returns/`.
