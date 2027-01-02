## Writing a Reference

A reference must let a cold reader follow it without guessing and without reopening files to re-derive the location. At a reference's target, the reader must find what the text holding the reference attributes to it.

The token for a section in a Spec of Record address is `§`. A space follows it. A space precedes it wherever a path or a parent title comes before it. A Spec of Record address takes the form [`§ Writing a Reference § A Spec of Record Address's Form`](#a-spec-of-record-addresss-form) gives. It is written inside a single backtick span.

A path is given from the project root.

A section is named by its full lineage of heading titles, one segment per level from the top of the file down to the target. A lineage starts below the level-1 heading. That heading is the file's own title rather than a section. A top-level section is one segment on its own. A child heading's Spec of Record address carries every ancestor's title down to it. A heading is unique only among the headings under its parent, as [`specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading`](/specs/methodology/sourcing-and-citation/titling-a-heading.md#titling-a-heading) has it. The `§` sign comes from statute citation, which walks a hierarchy from a title down to a subsection, as `42 U.S.C. § 1983(a)(2)` does.

A part of an instance of a construct implementing Keyed Construct ([`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct)) is a record, a row of a Basic Table or a part of a construct. The section holding it is a construct's section, a Basic Table's or a record section. A space parts that section's Spec of Record address from the brackets holding the key. The key selects one part from the section, as a query parameter selects one resource.

**Spacing and what an address names.** An address differing from its form in spacing alone names the place the form names. That holds for the spacing about a section token, within a heading's title, before the brackets and about a key's colon and semicolon. White space within a key's value is the value's own, and a value is matched as written. Every script reading an address or a spec annotation reads it through the one reader the skills share, so no two give different answers for one address. The spacing is still a fault. [`specs/methodology/spec-style/formatting.md § Formatting § Formatting Rules [Rule: reference-spacing]`](/specs/methodology/spec-style/formatting.md#formatting-rules) corrects it in the specs and the canon's code, and [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) has it corrected in an application's code. An address with any other fault names nothing and is reported.

**A part's key.** Each key and its value are a pair, written `Key: value`. The pairs stand in the order the Reference Key gives them. A semicolon and a space part them. No value a Spec of Record address names holds a semicolon ([`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct)). See example [`§ Writing a Reference § Example of selecting records by simple and composite keys`](#example-of-selecting-records-by-simple-and-composite-keys). A key is written as a path where [`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct) has a part named by one. See example [`§ Writing a Reference § Example of qualifying a key by its nested table`](#example-of-qualifying-a-key-by-its-nested-table).

**A key's value.** Each value is compared with the part's value after trimming the space around it. It must match exactly, as a title does, markup and all. One difference is set aside: a curly quotation mark or apostrophe and its straight form are compared as the same mark, so straightening either side changes no part a reference names. A Spec of Record address naming a value that holds a backtick opens and closes its span with one more backtick than the longest run in the value. The value then stands in the span verbatim. GitHub Flavored Markdown writes a code span holding backticks the same way.

A dotted path maps onto JSONPath's notation for selecting a member ([`specs/methodology/external-references.md § External References [Name: JSONPath]`](/specs/methodology/external-references.md#external-references)). JSONPath's elements as a dotted path writes them, each departure with its reason:

**Table Name:** JSONPath Elements \
**Reference Key:** JSONPath \
**Required:** Section, Treatment

| JSONPath | Section | Treatment | Departs For | Why |
|---|---|---|---|---|
| member-name-shorthand | 2.5.1.1 | differs: each level is a field label, its words parted by spaces, as `UML Elements.UML`. JSONPath's shorthand takes no name holding a space. JSONPath writes such a name in its bracket notation | the canon's form | a level is the name a reader knows a table or a key by, written as its section writes it, where brackets and quotes around each would bury the path |
| root identifier | 2.2.1 | not written: a path starts at the construct held by the section its Spec of Record address names, never at `$` | the canon's form | the section a Spec of Record address names already holds the construct a path starts from, so a root would say it twice |

**What has no Spec of Record address.** Of the content that is not a heading, only a part of a keyed instance has a Spec of Record address. A bold lead-in has none. [`specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading`](/specs/methodology/sourcing-and-citation/titling-a-heading.md#titling-a-heading) says when such content becomes a heading. A directory's `index.md` carries no heading lineage of its own.

**A title that names a kind of section rather than one particular section.** It resolves to no single heading anywhere. It is no Spec of Record address, and takes no `§`. See example [`§ Writing a Reference § Example of distinguishing a kind of heading from a section`](#example-of-distinguishing-a-kind-of-heading-from-a-section).

**A file name that names a kind of file rather than one particular file.** It names whatever file plays that part, in any directory or project the rule reaches, rather than the one file at a path. So it is no Spec of Record address. It is written as the bare file name, without a path. Where it matters whose file it is, the name is qualified by its owner, as in the product specs' `architecture.md`. See example [`§ Writing a Reference § Example of distinguishing a kind of file from a particular file`](#example-of-distinguishing-a-kind-of-file-from-a-particular-file).

**A file an `index.md`'s row summarizes.** The row names the file, or the folder, by its bare name, since it stands beside the `index.md`. The name is no Spec of Record address.

**A directory's `index.md`.** An `index.md` only lists what its directory holds, so it governs nothing and no sentence refers to one: a reader is sent to the file a row lists. A check may still read an `index.md` and find it wrong. So a place may be an `index.md`, written as the file's path, as [`specs/methodology/working-files/value-holding-places.md § A Value Holding Places`](/specs/methodology/working-files/value-holding-places.md#a-value-holding-places) writes a place.

### A Spec of Record Address's Form

The form a Spec of Record address takes is decided by what it locates, and, for a section, by whether the section stands in another file than the one it is written in. See example [`§ Writing a Reference § Example of writing each form of a Spec of Record address`](#example-of-writing-each-form-of-a-spec-of-record-address).

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** What is located, In another file?

| What is located | In another file? | Form |
|---|---|---|
| a section | false | the section token, then the section's lineage |
| a section | true | the file's path, the section token, then the section's lineage |
| a part of a keyed instance | - | the Spec of Record address of the section holding it, then the part's key in square brackets |
| a whole file | - | the file's path |
| a directory | - | the directory's path, closing with a slash |

### Where a Reference Sits

A sentence making several claims, each with its reference, is split into a sentence for each claim.

A reference sits where the work it does in its sentence puts it. See example [`§ Writing a Reference § Example of glossing a term where it appears`](#example-of-glossing-a-term-where-it-appears). See example [`§ Writing a Reference § Example of using a reference as the subject`](#example-of-using-a-reference-as-the-subject). Where that is:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** What the reference does \
**Annotations:** Why

| What the reference does | Where it sits | Why |
|---|---|---|
| supports a claim | closing the clause it supports, or in a sentence of its own | the reader then meets the claim before its source |
| glosses a term | just after the term, in parentheses | |
| is used as a name in its clause, as its subject or its object | where the name would stand | |

### Referring to Other Text

Other text is referred to, never pointed at by direction. A sentence speaking of text elsewhere, whether a section, a table, a step or a rule, names it by reference or by containment. Where no reference is allowed there, the sentence names the text by name. It never points at the text as "above", "below", "the next step" or "the preceding table".

A direction holds only while nothing moves. Reorder steps, insert a section or move a table, and every direction pointing across the change silently points at the wrong text. A reference follows its heading wherever the heading moves under the same parent. Once the heading moves elsewhere or is retitled, the reference fails loudly. The audit script reports it. A spec written with directions leaves that trap for whoever edits it next. A spec written with references can be reordered freely. Text worth referring to sits in a section of its own. Where it does not, it is given a heading before it is referred to ([`specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading`](/specs/methodology/sourcing-and-citation/titling-a-heading.md#titling-a-heading)).

#### Direction Wordings

A sentence introducing the block directly under it says what the block is for, never where it is. Nothing goes between such a sentence and its block. The reader would otherwise hear one thing introduced and see another. Text that must introduce something further away is no such sentence. The content it introduces is given a section of its own and referred to.

Whether a wording is a direction:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Wording \
**Annotations:** Such As, Why \
**Default Output:** true \
**Why:** A wording no row names, however it is phrased, sends the reader to other text, which holds only while nothing moves.

| Wording | A direction | Such As | Why |
|---|---|---|---|
| containment, naming what a section or file containing the text holds | false | "this section's life cycle", "this Workflow's steps" | text moved within what it names stays within it |
| a word whose subject is where something sits | false | a heading one level below another, a node drawn above the flow | it sends the reader to no text |
| a sentence introducing the block directly under it: a table, a list, a code block or a construct | false | "These parts:", "The following Algorithm:" | its place joins the two, so both move together |

### Citing From Code

Code names a spec it relies on with a spec annotation. A spec annotation is a plain comment on a line of its own, in the comment syntax of the code's language. It is never a documentation comment. It is never a language's own annotation either. A comment compiles the same in every language, and a reader needs no tool to know one.

Spec of Record annotations use `@tag: value`. A colon and one space separate the tag from its value. For a spec annotation the value is one citation. Punctuation inside the citation belongs to the address. The citation is written as the Spec of Record address [`§ Writing a Reference`](#writing-a-reference) gives for a section in another file, a part in another file or a whole file. An annotation names a file, and a heading, that exist. It makes the link one spec makes to another, and is held to the same guarantee. Where a heading, a file or a part's key an annotation names is renamed or moved, every annotation naming it is updated in the same edit, as [`specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading`](/specs/methodology/sourcing-and-citation/titling-a-heading.md#titling-a-heading) has a retitled heading's references updated. The annotation is kept in the code it describes. It then moves with that code through every refactor, where a map kept in a file of its own would drift. The citation drops the backticks a Spec of Record address takes in a spec. The tag marks where the citation begins, and the line marks where it ends.

[`specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed`](/specs/methodology/sourcing-and-citation/which-references-are-allowed.md#which-references-are-allowed) says what each tag may cite. Each tag has a rule of its own saying what carries it:
- `@app-spec`, in the code the application specs govern, as [`specs/methodology/code.md § Citing the Specs From Code`](/specs/methodology/code.md#citing-the-specs-from-code) has it;
- `@canon-spec`, in a registered skill's scripts, the code the skills share and the tests of a skill's script, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill) has it.

See example [`§ Writing a Reference § Citing From Code § Example of writing spec annotations in code`](#example-of-writing-spec-annotations-in-code).

In a language with block comments only, each annotation is a block comment of its own on one line. Its citation ends before the closer. A heading holding that language's comment closer cannot be cited from code in that language.

**What an annotation covers.** A definition here is a function, a method or a class. What an annotation covers is decided by where it stands:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A definition starts under it?, It stands in a definition?, It opens its file?

| A definition starts under it? | It stands in a definition? | It opens its file? | It Covers |
|---|---|---|---|
| true | - | - | that definition |
| false | true | - | the definition it stands in |
| false | false | true | the module, which is the whole file |
| false | false | false | the statement under it |

**Several annotations together.** A unit, or a copy a script holds of values a spec states, may answer to several specs, a product promise and the technical section making it true among them. It carries an annotation for each. The annotations stand on consecutive lines. Each line holds one citation. One citation to a line keeps each citation readable, and makes its change a line of its own in a diff. It also leaves a heading free to hold any punctuation. The annotations are sorted in plain character order of the citation. The list then has one order whoever writes it, and two changes to it collide less often.

**Naming the canon.** In a registered skill's scripts, the code the skills share and the tests' code, a spec annotation is the one place the canon is named. No other comment and no docstring names a section of the canon by a section sign. None names a file of the canon by its path or its file name. A name in prose beside the code is read by no check, so when the canon changes, nothing points at it. An annotation is checked as a reference in a spec is.

#### Check Reference

[`specs/methodology/rule-checks/citing-from-code.md § Citing From Code`](/specs/methodology/rule-checks/citing-from-code.md#citing-from-code)

#### Example of writing spec annotations in code

##### Example Introductions

**Records:**
  - **Name:** writing-spec-annotations-in-code \
    **Purpose:** Example to follow \
    **Expected Behavior:** Put each tag and its full citation on a separate comment line.

##### Specimen

```
// @app-spec: specs/application/technical/example-service/example.md § Parent § Child
# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct
```

### A Reference's Link

A reference in a file a person reads on GitHub is also a link the reader can follow. The reference's Spec of Record address is the link's text. See example [`§ Writing a Reference § A Reference's Link § Example of linking a reference to a section`](#example-of-linking-a-reference-to-a-section).

The Spec of Record address identifies, and the link navigates. The Spec of Record address stays the exact location. The link reaches the closest place GitHub can address. GitHub addresses a heading by a flat anchor, which loses the heading's lineage. Where the two disagree, the Spec of Record address is right.

What [`§ Writing a Reference`](#writing-a-reference) has as no Spec of Record address carries no link, as a bare file name in an `index.md`'s row carries none. An `index.md` named as a place carries none either: it stands in a working file, where no link belongs.

**Who writes a link.** An author writes only the reference. The `--refresh-links` option of [`.ai/skills/design-specs/`](/.ai/skills/design-specs) writes and refreshes every link. A design's apply runs it once the text its steps call for is written. Every script reading a reference sets its link aside first. [`.ai/skills/audit-specs/`](/.ai/skills/audit-specs) reports each fault of a link:
- a reference missing its link;
- a link not reaching what its reference resolves to;
- a link where none belongs.

Whether a reference carries a link, and what the link reaches, is decided by the facts:
- **Do links belong here?** `true` in `README.md`, in the files under [`docs/`](/docs) and in every spec but [`specs/AGENTS.md`](/specs/AGENTS.md), outside a fenced block, outside front matter and outside a heading.
- **Does GitHub serve the target?** `true` for a file version control tracks. In a project without version control, `true` for every file but a working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)), since a working file would be kept out of version control.
- **The reference.** What it is, as the values list it.

What each value of the reference is:
- "a field's value", for the value of a Construct, an Extends or an Implements field, whatever it names;
- "a part", for a part of a keyed instance, a record or a row;
- "a section in another file" or "a section in the same file", for any other reference to a section;
- "a whole file or a directory", for a whole file, named by its path from the project root, or a directory that is no document, as a skill's folder is.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Do links belong here?, Does GitHub serve the target?, The reference \
**Annotations:** Why \
**Input Values:**
  - The reference: "a section in another file", "a section in the same file", "a part", "a whole file or a directory", "a field's value"

| Do links belong here? | Does GitHub serve the target? | The reference | Link Target | Why |
|---|---|---|---|---|
| false | - | - | no link | agents read the skills and each `AGENTS.md` |
| true | false | - | no link | GitHub serves only a file version control tracks |
| true | true | "a section in another file" | the path from the repository's root, then the anchor of the heading referred to: `/path#anchor` | |
| true | true | "a section in the same file" | the anchor of the heading referred to: `#anchor` | |
| true | true | "a part" | the link of the section holding it, the Spec of Record address's key naming the part | |
| true | true | "a whole file or a directory" | that path, with no closing slash: `/path` | |
| true | true | "a field's value" | no link | the value declares what a definition or an instance is |

#### A Heading's Anchor

A heading's anchor follows GitHub's convention, which GitHub Flavored Markdown does not define ([`specs/methodology/external-references.md § External References [Name: GFM]`](/specs/methodology/external-references.md#external-references)). A title met again in the same file takes `-1`, `-2` and so on after its anchor, in the order the headings stand. A reference is first resolved to its one heading by the lineage in its Spec of Record address. Its link then reaches that heading even where titles repeat. What each character of the title becomes in the anchor:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Character \
**Default Output:** nothing, the character being dropped

| Character | In the anchor |
|---|---|
| a letter | the letter in lowercase |
| "a digit", "a hyphen", "an underscore" | the character itself |
| a space | a hyphen |

#### Example of linking a reference to a section

##### Example Introductions

**Records:**
  - **Name:** linking-a-reference-to-a-section \
    **Purpose:** Example to follow \
    **Expected Behavior:** Keep the full Spec of Record address as the label and use the target heading as the anchor.

##### Specimen

```markdown
[`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Referring to Other Text`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#referring-to-other-text)
```

### Example of writing each form of a Spec of Record address

#### Example Introductions

**Records:**
  - **Name:** writing-each-form-of-a-spec-of-record-address \
    **Purpose:** Example to follow \
    **Expected Behavior:** Give the path only for another file, and the key only for a part.

#### Specimen

```
A section in the same file           § Title
A nested section in the same file    § Parent § Child
A part in the same file              § Section [Key: value]
A part in another file               path/from/root.md § Section [Key: value; Key: value]
A section in another file            path/from/root.md § Parent § Child
A whole file                         path/from/root.md
A directory                          path/from/root/
```

### Example of selecting records by simple and composite keys

#### Example Introductions

**Records:**
  - **Name:** selecting-records-by-simple-and-composite-keys \
    **Purpose:** Example to follow \
    **Expected Behavior:** Write key pairs in the order the reference key declares.

#### Specimen

`[Name: Session Timeout]` selects an Open Questions record. `[Country: Canada; Tax Year: 2025]` selects a row using both key fields.

### Example of qualifying a key by its nested table

#### Example Introductions

**Records:**
  - **Name:** qualifying-a-key-by-its-nested-table \
    **Purpose:** Example to follow \
    **Expected Behavior:** Write the table's name before the key where the construct keeps its keys in more than one table.

#### Specimen

`[States.State: open]` selects the open state in the States table.

### Example of glossing a term where it appears

#### Example Introductions

**Records:**
  - **Name:** glossing-a-term-where-it-appears \
    **Purpose:** Example to follow \
    **Expected Behavior:** Put the glossary citation immediately after the term.

#### Specimen

The design frame ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)) bounds the change.

### Example of using a reference as the subject

#### Example Introductions

**Records:**
  - **Name:** using-a-reference-as-the-subject \
    **Purpose:** Example to follow \
    **Expected Behavior:** Keep a source used as the subject in subject position.

#### Specimen

[`specs/methodology/spec-style/markdown.md § Emphasis`](/specs/methodology/spec-style/markdown.md#emphasis) sets the form of emphasis.

### Example of distinguishing a kind of heading from a section

#### Example Introductions

**Records:**
  - **Name:** distinguishing-a-kind-of-heading-from-a-section \
    **Purpose:** Example to follow \
    **Expected Behavior:** Use a section's Spec of Record address only where the target identifies one particular section.

#### Specimen

A rule referring to `Test Scenarios` generally, where the level varies by context, names a kind. A rule referring to one file's own `## Glossary` names a section.

### Example of distinguishing a kind of file from a particular file

#### Example Introductions

**Records:**
  - **Name:** distinguishing-a-kind-of-file-from-a-particular-file \
    **Purpose:** Example to follow \
    **Expected Behavior:** Use the path from the project root for one particular file.

#### Specimen

A rule referring to any directory's `architecture.md` names a kind, and [`specs/methodology/architecture.md`](/specs/methodology/architecture.md) names one file.
