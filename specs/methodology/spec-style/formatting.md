## Formatting

The canon and the application specs follow the same formatting rules. A user can have [`.ai/skills/ensure-spec-format/`](/.ai/skills/ensure-spec-format) check or correct either set, both sets or selected files. A selection by scope takes the operative files and shared overviews under [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs). A fixture requires an explicit selection. Formatting a spec gives no authority to edit application code.

Checking and correcting use one script in the shared library. A check reports the file, line and rule for each proposed correction and explains anything it cannot decide. Correction makes the same changes a check predicts. It leaves a compliant file untouched. A second pass over corrected text makes no change.

### Formatting Rules

**Reference Key:** Rule \
**Required:** Correction

| Rule | Correction |
|---|---|
| line-endings | Write LF for each line ending in governed text, in storage and on disk. Read CRLF as well. Keep the presence or absence of the final line ending. |
| blank-lines | Separate elements as [`specs/methodology/spec-style/markdown.md § Blank Lines`](/specs/methodology/spec-style/markdown.md#blank-lines) directs. |
| list-indentation | Align an item's continuation with its text under [`specs/methodology/spec-style/markdown.md § Markdown`](/specs/methodology/spec-style/markdown.md#markdown). Place a field's list under its key as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) directs. |
| tabs | Replace tabs in Markdown indentation with spaces to the same columns at four-column tab stops. |
| field-breaks | Give each line of a block of fields the ending [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) requires. |

Only line endings apply outside Markdown. Keep words, field values, item membership, record relationships, references and literal text intact. An apparent directive in an example has no effect on its surroundings. Where a correction could change ownership, the script leaves the uncertain text alone and reports the location and reason. An agent decides only what the rules and the file leave open.

### Formatting Exclusions

An author can exclude named rules where whitespace carries information. Write a standalone HTML comment with the tag, a colon, one space and the rule names from [`§ Formatting § Formatting Rules`](#formatting-rules), separated by a comma and a space. A citation takes a single address under [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code). The comma separates names only in a formatting directive.
- `<!-- @format-specs-disable-file: line-endings -->` preserves line endings throughout the file. Put it before the first element after any front matter.
- `<!-- @format-specs-disable-next: blank-lines, list-indentation, line-endings -->` excludes those rules for the next element, including its continuations and children. The gap before an element belongs to it. The next sibling receives the usual checks.

Each exclusion ends with its target. All other rules still apply. For material that cannot carry a comment, supply the file and excluded rules separately to the script. Preserve the chosen endings of test inputs and the exact bytes of copied evidence. An exclusion changes no substantive check. Report an unknown, missing or repeated rule, malformed tag or missing target at its source. Leave the file unchanged when the extent of an exclusion is uncertain.

### Delivering Formatted Text

Each skill uses the shared rules when it writes text. Correct it before anyone relies on its exact form, including before review, a stamp or approval. Preserve the text accepted at that point. At design completion check the files the design may change. Resolve any remaining correction before delivery and repeat the affected checks after a change.

A repository can store LF and still supply CRLF on checkout. An LF checkout rule can also leave CRLF in the Git index. Check the stored endings and effective checkout rules as well as the bytes on disk. Report missing protection separately from corrections. Limit checkout rules to the governed paths. Where endings are data, protect those bytes against conversion in either direction. A copy taken from disk must preserve the source bytes. Reject a selection containing saved evidence before changing any file.
