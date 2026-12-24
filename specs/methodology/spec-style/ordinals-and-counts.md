## Ordinals and Counts

Avoid a number that restates what a reader can already see. A number restating a list's order or its size goes stale silently the moment an item is added or moved. So does everything that refers to it. Say what things are, what they mean, or cite where they are. Whoever needs a count can count them when they do the work.
- Nothing is numbered: not a heading, a bold lead-in, or a list item.
- Nothing refers to an item by its position, by number or by word. See example [`§ Ordinals and Counts § Example of referring to the position of a step`](#example-of-referring-to-the-position-of-a-step). Refer to it by its name.
- Nothing says how many things a list or the project holds. Name them, describe them, or cite them.

Numbers that carry value stay. An Algorithm table keeps its numbered steps. A reference to one of those steps keeps its number. That numbering is an industry standard a cold agent reads without further instruction, as a software engineer would ([`specs/methodology/modeling-constructs.md`](/specs/methodology/modeling-constructs.md)). A Gherkin scenario keeps its numbers. They are the data of the test case it states in full. A value is not a count. Naming a pair, "both", "either" or "the two", is not one either. See example [`§ Ordinals and Counts § Example of retaining numbers that define a limit`](#example-of-retaining-numbers-that-define-a-limit). Text may say where something sits on the page. It never refers to the thing by that place. Other text is cited ([`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Referring to Other Text`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#referring-to-other-text)).

### Example of referring to the position of a step

#### Example Introductions

**Records:**
  - **Name:** referring-to-the-position-of-a-step \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Use the stable name of the step. \
    **Warning Sign:** The references depend on the current order. \
    **Consequence:** Inserting or moving a step changes what the directions select.

#### Specimen

The directions refer to "step 5", "the second" and "the latter".

### Example of retaining numbers that define a limit

#### Example Introductions

**Records:**
  - **Name:** retaining-numbers-that-define-a-limit \
    **Purpose:** Example to follow \
    **Expected Behavior:** Keep quantities that express a rule.

#### Specimen

A two-week window, a floor of two options and exactly one home each define a requirement that survives reordering.
