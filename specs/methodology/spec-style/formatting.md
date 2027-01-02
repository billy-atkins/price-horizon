## Formatting

The canon and the application specs follow the same formatting rules. A user can have [`.ai/skills/ensure-spec-format/`](/.ai/skills/ensure-spec-format) check or correct either set, both sets or selected files. A selection by scope takes the operative files and shared overviews under [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs). A fixture requires an explicit selection. A selection takes durable files alone, the directories and files that section names. A working file is never selected: the script that writes one writes it in form, and a copy kept as evidence keeps its bytes. Formatting a spec gives no authority to edit application code.

Checking and correcting use one script in the shared library. A check reports the file, line and rule for each proposed correction. For each place it leaves as written it reports the file, the line and the cause. Correction makes the same changes a check predicts. It leaves a compliant file untouched. A second pass over corrected text makes no change.

### Formatting Rules

**Reference Key:** Rule \
**Required:** Correction

| Rule | Correction |
|---|---|
| line-endings | Write LF for each line ending in governed text, in storage and on disk. Read CRLF as well. Keep the presence or absence of the final line ending. Leave and report a line ending of more than one carriage return, and a carriage return standing alone inside a line of a file whose lines end with LF. |
| blank-lines | Separate elements as [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) directs. |
| list-indentation | Align an item's continuation with its text under [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown), a line of the item's paragraph standing short of its text among them. Place a field's list under its key as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) directs, and move each line an item holds with it, a fenced block's lines among them. Bring a field's key standing one column out of line with the key opening its paragraph into line, and a field's fenced value standing one column out of its place into it. |
| tabs | Replace tabs in Markdown indentation with spaces to the same columns at four-column tab stops. |
| field-breaks | Give each line of a block of fields the ending [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) requires. |
| list-markers | Open each bulleted item with a hyphen and one space, as [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown) has an item open. Give a numbered item one space after its number and its mark, and keep the number and the mark as written. Move each line an item holds with its text. |
| field-spacing | Write one space after a field's key, as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) has a field written. |
| quotation-marks | Write a curly quotation mark or apostrophe in prose as its straight form, as [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown) has the marks written. Leave one in code. |
| item-order | Sort the items of a Sources list or a Diagrams list, each one reference on one line, into the order [`specs/methodology/diagrams.md § Diagrams`](/specs/methodology/diagrams.md#diagrams) gives them. |
| reference-spacing | Give a Spec of Record address held on one line in a code span the spacing [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#a-spec-of-record-addresss-form) gives it, its keyed part's among it. Give a formatting directive the spacing [`§ Formatting § Formatting Exclusions`](#formatting-exclusions) gives it. In a code file of the canon, give a `@canon-spec` annotation the spacing [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code) gives it. |

Outside Markdown only line endings apply, and reference-spacing in a code file of the canon. An application's `@app-spec` annotations are corrected as [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) has it, never by the formatter. Keep words, field values, item membership, record relationships, the place each reference names and literal text intact. An apparent directive in an example has no effect on its surroundings. An agent decides only what the rules and the file leave open.

**What a correction never changes.** Formatted text means what it meant. A correction changes spacing, a bulleted item's marker, a curly mark or the order of a sorted list, and nothing a reader takes as the text's meaning. A form the rules above do not name is left for the audit to report, a numbered list where the canon has a bulleted one, emphasis written with underscores and a dash among them.

**What no rule is applied within.** A raw HTML block and display math between two lines of `$$` are each left whole with the blank lines beside them, since no element is named for them there. Nothing in one is corrected or reported.

**What is left and reported.** Where a correction could change what the text is read as, the script leaves that text as written and reports its line and the cause. It still corrects the rest of the file. Each of these is left:
- a curly mark in a table's cell;
- two lists standing together that one marker would join;
- a field's key two columns beyond the key above it with no blank line between;
- a heading written with an underline;
- a blank line above a list item that the paragraph above would take in without it;
- a line of a list item or an item of a field's list that depends on a tab the tabs rule is kept from;
- a line short of its list item's text that a move could make another element, a quote's line among them;
- a Spec of Record address or an annotation with a fault other than its spacing.

Where the script cannot tell that a correction keeps the text's reading, it leaves the section holding the doubt as written, from its heading to the next, and reports the section's lines. A doubt in one section keeps no correction from another.

### Formatting Exclusions

An author can exclude named rules where whitespace carries information. Write a standalone HTML comment with the tag, a colon, one space and the rule names from [`§ Formatting § Formatting Rules`](#formatting-rules), separated by a comma and a space. A citation takes a single address under [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code). The comma separates names only in a formatting directive.
- `<!-- @format-specs-disable-file: line-endings -->` preserves line endings throughout the file. Put it before the first element after any front matter.
- `<!-- @format-specs-disable-next: blank-lines, list-indentation, line-endings -->` excludes those rules for the next element, including its continuations and children. The gap before an element belongs to it. The next sibling receives the usual checks.

Each exclusion ends with its target. All other rules still apply. For material that cannot carry a comment, supply the file and excluded rules separately to the script. Preserve the chosen endings of test inputs and the exact bytes of copied evidence. An exclusion changes no substantive check. Report an unknown, missing or repeated rule, malformed tag or missing target at its source. A comment written near enough to a directive that its writer meant one is read as a directive, a misspelled tag among them, so it never passes as a plain comment. A directive that cannot be read keeps what it stands over from every rule, the next element or the file, since its writer meant some protection. A directive whose only fault is its spacing is honoured, and its spacing is corrected.

### Delivering Formatted Text

Each skill uses the shared rules when it writes text. Text a script writes is in form as written, so a check run on a file a script has just written reports nothing the script wrote. Correct it before anyone relies on its exact form, including before review, a stamp or approval. Preserve the text accepted at that point. At design completion check the files the design may change. Resolve any remaining correction before delivery and repeat the affected checks after a change.

A repository can store LF and still supply CRLF on checkout. An LF checkout rule can also leave CRLF in the Git index. Check the stored endings and effective checkout rules as well as the bytes on disk. Report missing protection separately from corrections. Limit checkout rules to the governed paths. Where endings are data, protect those bytes against conversion in either direction. A copy taken from disk must preserve the source bytes. Reject a selection naming a working file before changing any file.
