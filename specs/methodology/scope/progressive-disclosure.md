## Progressive Disclosure

An agent loads what its current step needs, when the step needs it, descending only as far as the step requires:
- from [`specs/AGENTS.md`](/specs/AGENTS.md), which sends a change to the procedure that governs it,
- to that procedure's step and the instruction file it forks to,
- to a directory's `index.md`,
- to a file,
- and to the section a citation names.

Browsing and following a citation each reach a file, and they stay apart. Browsing goes through each directory's `index.md`, read first, and then what it lists, in its order. A parent directory is read before the directories under it. The directory's authors set that order ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)). A citation is read where it points, a file or a section of one however deep in a directory, with no `index.md` read on its way. A document laid out as a folder is reached through its folder's `index.md`. Each of its file units is reached through the citation naming it where it is used. So a reader, an agent or a script loads only what its work needs.

What is loaded long before it is needed sits behind everything loaded since, and competes with all of it. What is loaded at the step that needs it is at the front of the agent's attention, and carries its full weight.

Worked examples teach applying the canon's forms, as [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) has an example teach. They are loaded the same way. An agent loads an example only where its step needs one.

The standalone collection sits in [`specs/methodology/examples/`](/specs/methodology/examples), a tree whose path names what each example shows. So an agent that knows what it needs knows where it is. A Java package's name is its directory in the same way. The path runs broad to narrow, a subject and then a topic within it. See example [`§ Progressive Disclosure § Example of choosing a subject and topic`](#example-of-choosing-a-subject-and-topic). The directories at one level are one kind of thing. A subject's topics are the things its section of the canon defines. The construct subject's topics, for one, are the constructs and the Fact they declare. Each directory takes the canon's name for the thing ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)). The name is singular and in kebab-case ([`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion)).

An example sits under the topic it shows, whichever file states the topic's rule. One showing several topics sits under the one it is chiefly about. The section stating a topic's rule names the topic's directory, whose `index.md` describes each example.

The glossary's terms, [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary), are held in the one methodology file loaded ahead of need. An agent reads them with [`specs/AGENTS.md`](/specs/AGENTS.md) before any step. An agent that has not read them cannot know a word is one of them. The glossary's rules for writing an entry and for using an abbreviation are loaded as any other file is, at the step that needs them.

Progressive disclosure governs when to read, not how much. Whatever is loaded is read in full. It is read fresh rather than recalled ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-fresh)). A task whose unit is a whole directory, an audit reading one whole among them, loads the whole directory.

### Referring to a Worked Example

At the canon instruction a worked example illustrates, write `See example` followed by a reference to the full section lineage of that case. Refer to each distinct case separately where the instruction offers more than one. The destination follows [`specs/methodology/spec-style/clear-prose.md § Clear Prose § Example Introduction`](/specs/methodology/spec-style/clear-prose.md#example-introduction). When applying an unfamiliar instruction, follow its reference to the case and read the introduction before using the specimen. Browse the topic directory and its index when choosing among examples. Write the reference as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) has one written.

#### Script Checks

**Records:**
  - **Name:** example-citation-reaches-case \
    **Tests:** each point-of-use reference to an example names one existing case section with its own introduction \
    **Reads:**
      - `canon-specs`

    **Carried Out By:**
      - [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) `--check-scope`

### Example of choosing a subject and topic

#### Example Introductions

**Records:**
  - **Name:** choosing-a-subject-and-topic \
    **Purpose:** Example to follow \
    **Expected Behavior:** Select the subject first and its topic second.

#### Specimen

For a dependency graph, open [`specs/methodology/examples/construct/dag/`](/specs/methodology/examples/construct/dag). For a calendar, open [`specs/methodology/examples/time/calendar/`](/specs/methodology/examples/time/calendar).
