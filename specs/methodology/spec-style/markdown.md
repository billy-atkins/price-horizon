## Markdown

Each Markdown file in scope is written in GitHub Flavored Markdown ([`specs/methodology/external-references.md § External References [Name: GFM]`](/specs/methodology/external-references.md#external-references)). [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) sets a field's form. A bulleted list item opens with a hyphen and one space, so one marker tells every item. A numbered item opens with its number, its mark and one space. [`specs/methodology/spec-style/ordinals-and-counts.md § Ordinals and Counts`](/specs/methodology/spec-style/ordinals-and-counts.md#ordinals-and-counts) says where a list is numbered. A line continuing a list item is indented to the item's text ([`§ Markdown [GFM Elements.GFM: lazy continuation line]`](#markdown)). A list item ends before the first line that is not blank and is indented less than its text. A quotation mark and an apostrophe in prose are written straight, as a keyboard types them. A raw HTML block and display math are no element of the canon's, and no rule of layout is applied within one. A fenced block whose info string is `markdown` holds a file of its own. Each check reading the block reads that file from the line directly beneath the opening fence to the line directly above the closing one. Toward what stands outside it, the block is one code block.

**What the mapping means.** The canon writes GFM's blocks as GFM does, except for the departures GFM Elements gives. Where a form of the canon's is one of GFM's elements, as each paragraph of a block of fields is GFM's paragraph, the canon names the element its own way. GFM Elements maps each element so named, and each element the canon writes otherwise, as [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard`](/specs/methodology/sourcing-and-citation/external-reference.md#a-mapping-onto-a-standard) has a mapping written. A reader then finds the standard's term for each form and the reason for each departure. GFM's elements as the canon writes them:

**Table Name:** GFM Elements \
**Reference Key:** GFM \
**Required:** Section, Treatment

| GFM | Section | Treatment | Departs For | Why |
|---|---|---|---|---|
| paragraph | 4.8 | the same, a block of fields' paragraph | | |
| hard line break | 6.12 | the same, a field's end, written as a backslash, a space before it | | |
| list item | 5.2 | the same, a record, a list item opening a field's key | | |
| lazy continuation line | 5.2 | not written, a line continuing a list item indented to the item's text | the canon's form | a reader and a script tell where an item ends by its indentation alone |

## Blank Lines

Items of one kind stand together, in the order they are read. A blank line separates groups that differ. A reader then sees a file's shape at a glance and chooses which group to read in detail. A code style groups like statements the same way. Each line of a file opens or continues one element. The kinds of element:
- a heading;
- a field: a line opening a field's key, as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) has one;
- a record: a list item opening a field's key;
- a list item: any other;
- a table;
- a code block, fenced or indented;
- a thematic break;
- front matter;
- a paragraph: any other text, a lead-in among it.

Each code block is one element toward the lines around it. A fenced block whose info string is `markdown` is read as [`§ Markdown`](#markdown) has it.

The condition Ends a list item? of this section's table is true where the element above is a list item's last line and the element below stands outside that item, as [`§ Markdown`](#markdown) has a list item end. A nested record's last field ends its item before the outer record's next field. A record's last field ends its item before the next record. The condition Nested beneath the field above? is true where the element below is a field whose key stands two spaces beyond the key of the field above, as [`specs/methodology/modeling-constructs.md § Fields § A Nested Construct`](/specs/methodology/modeling-constructs.md#a-nested-construct) has a nested block stand. The rows of this section's table for groups that differ give each blank line GFM needs.

A blank line missing where this section's table gives true is reported. So is a blank line standing where it gives false. Where a blank line falls:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The element above, The element below, Ends a list item?, Nested beneath the field above? \
**Annotations:** Why \
**Input Values:**
  - The element above: "front matter", "a heading", "a paragraph", "a field", "a record", "a list item", "a table", "a code block", "a thematic break"
  - The element below: "a heading", "a paragraph", "a field", "a record", "a list item", "a table", "a code block", "a thematic break"

| The element above | The element below | Ends a list item? | Nested beneath the field above? | A blank line between? | Why |
|---|---|---|---|---|---|
| "a field", "a record" | "a field" | false | true | true | where no blank line stands, GFM reads the nested block's first field as continuing the field's paragraph |
| "a field", "a record" | "a field" | false | false | false | a block's fields are one paragraph, whose hard line breaks render each field on a line of its own |
| "a field", "a record" | "a list item", "a record" | false | - | false | a field's list, of plain items or of records, belongs to its key |
| "a field", "a record" | "a field", "a list item", "a record" | true | - | true | where no blank line stands, GFM reads the line as continuing the item it ends |
| "a field", "a record" | not("a field", "a list item", "a record") | - | - | true | where no blank line stands, GFM joins a paragraph to the block above it |
| "a paragraph", "a list item" | "a list item" | - | - | false | a list belongs with the sentence or the lead-in introducing it. A plain list's items are one group |
| "a paragraph", "a list item" | not("a list item") | - | - | true | where no blank line stands, GFM joins two paragraphs. It reads a paragraph's line after a list item as continuing the item |
| not("a field", "a record", "a paragraph", "a list item") | - | - | - | true | where no blank line stands, GFM adds a paragraph's line to a table above it as a row |

## Bold Lead-ins

A bold lead-in labels a paragraph or a list item for a reader scanning the page. It is a bold phrase opening the paragraph or the item. It ends in a period inside the bold, as the run-in heading of edited writing does. See example [`§ Bold Lead-ins § Example of punctuating a bold lead-in`](#example-of-punctuating-a-bold-lead-in). A lead-in phrased as a question ends in its question mark. The sentence after it opens with a capital.

A lead-in is not a field ([`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields)), whose key is a field label ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). The character closing the bold alone tells the two apart, whatever their casing. A colon makes a field. A period or a question mark makes a lead-in. A bold phrase opening a line closes on nothing else.

A lead-in is written in sentence case, as a requirement of style. Its first word opens with a capital. Every other word is lowercase but a name keeping its own casing: a construct's or a field's, a term an outside standard names, or a proper noun.

A lead-in introducing the block beneath it (a list, a table or paragraphs) stands on a line of its own. Otherwise the text it introduces follows it on its line.

A lead-in at a rule's home names what it labels. It states no rule.

Nothing looks a lead-in up by name. Nothing refers to one ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference)). Its words are the author's own, defined by no form.

### Example of punctuating a bold lead-in

#### Example Introductions

**Records:**
  - **Name:** punctuating-a-bold-lead-in \
    **Purpose:** Example to follow \
    **Expected Behavior:** Place the period inside the bold span.

#### Specimen

`**The test.**` Read the sentence aloud.

## Emphasis

Emphasis is italic, `*word*`, on a word or a short phrase inside a sentence, where stress changes what the sentence means. Italic is the one emphasis. Bold, `**word**`, marks only a field ([`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields)) or a bold lead-in ([`§ Bold Lead-ins`](#bold-lead-ins)), both opening a line. A line never opens with italic. A phrase opening a line to label it is a lead-in. A point that needs more than italic is given structure instead: a sentence of its own, a lead-in, or, for a rule that must hold, a Constraint ([`specs/methodology/modeling-constructs.md § Constructs § Constraint`](/specs/methodology/modeling-constructs.md#constraint)).

## Literal Text

Backticks mark literal text: something written exactly so elsewhere, such as a path, a Spec of Record address, an identifier, a field's key, a heading's title, a value or a command. A reader can then copy it, and a script can match it. A span opens and closes with one backtick. Literal text then holds no backtick. The exception is a Spec of Record address carrying a key value that holds one, whose span [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) widens. A name is not literal text: a product, a method, a company, or a role is written plain, capitalized as a proper noun. A record type's Plural Name is literal where it stands for a section's title. Write the concept in plain prose. See example [`§ Literal Text § Example of distinguishing a title from its concept`](#example-of-distinguishing-a-title-from-its-concept).

### Example of distinguishing a title from its concept

#### Example Introductions

**Records:**
  - **Name:** distinguishing-a-title-from-its-concept \
    **Purpose:** Example to follow \
    **Expected Behavior:** Use backticks for the literal heading.

#### Specimen

Write `Open Questions` when referring to the title. Write "an open question" when referring to the concept.
