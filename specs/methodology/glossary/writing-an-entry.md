## Writing an Entry

**What earns an entry.** A term earns an entry as [`§ Writing an Entry § What Earns an Entry`](#what-earns-an-entry) decides.

**The term.** An entry gives the bare term, without markup or any of its other names. Each term is listed once. The glossary's table, [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md), is sorted by term.

**The definition.** A definition building on a term the glossary defines opens with that term as its genus, the broader kind the term belongs to. A term then builds on the terms it rests on rather than restating them. After the genus, the definition states what sets the term apart. A standalone definition, building on no term the glossary defines, needs no genus. A use the term must not be mistaken for opens with `Not`.

**A borrowed term.** A term defined in one author's or one body's published work, rather than common to many, ends its definition with that work, before its other names. The definition names the work in prose: `After {whose account}, in {work}.`

**Other names.** A term's one abbreviation goes in its Abbreviation column. It stands there bare, in letters and digits alone, with no markup. A term with no abbreviation leaves the column empty. A definition ends with the term's other full names, written `Also called X.` Several are separated by commas. Each name belongs to that term alone.

**No references.** The glossary's entries hold no reference. They then read as a dictionary: a definition stands on its own and on the terms beside it.

### What Earns an Entry

Whether a term earns an entry in [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary) is decided by the questions:
- **A meaning of its own?** Whether the term has a meaning in Spec of Record that training knowledge alone would not give. Such a term is coined by the methodology, overloaded with another meaning nearby, used across areas in a narrow sense or adopted as shorthand for a principle. A general word used in its general sense has no such meaning, whatever rules a file states about it.
- **Used past one section?** Whether the term's uses reach past one section and the places citing that section.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A meaning of its own?, Used past one section? \
**Annotations:** Why

| A meaning of its own? | Used past one section? | Earns an Entry? | Why |
|---|---|---|---|
| true | true | true | |
| true | false | false | the section defines the term where the term is used, and an entry would cost every agent a reading |
| false | - | false | |

Every agent reads the glossary before any work, as [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure) has it.
