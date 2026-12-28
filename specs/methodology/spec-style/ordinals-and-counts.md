## Ordinals and Counts

Avoid a number that restates what a reader can already see. A number restating a list's order or its size goes stale silently the moment an item is added or moved. So does everything that refers to it. Say what things are, what they mean, or refer to where they are. Whoever needs a count can count them when they do the work.
- Nothing is numbered: not a heading, a bold lead-in, or a list item.
- Nothing refers to an item by its position, by number or by word. See example [`§ Ordinals and Counts § Example of referring to the position of a step`](#example-of-referring-to-the-position-of-a-step). Refer to it by its name.
- Nothing says how many things a list or the project holds. Name them, describe them, or refer to them.

Numbers that carry value stay. An Algorithm's steps keep their numbers, as [`specs/methodology/modeling-constructs.md § Constructs § Algorithm`](/specs/methodology/modeling-constructs.md#algorithm) has them numbered. A sentence naming one of those steps keeps the step's number. A cold agent reads numbered steps without further instruction, as a software engineer would. A Gherkin scenario keeps its numbers. They are the data of the test case it states in full. A value is not a count. Naming a pair, "both", "either" or "the two", is not one either. See example [`§ Ordinals and Counts § Example of retaining numbers that define a limit`](#example-of-retaining-numbers-that-define-a-limit). How text refers to other text without pointing at its place on the page is as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Referring to Other Text`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#referring-to-other-text) has it.

### Example of referring to the position of a step

#### Example Introductions

**Records:**
  - **Name:** referring-to-the-position-of-a-step \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Use the stable name of the step. \
    **Warning Sign:** The directions depend on the current order. \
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
