## Counterpart Currency

This check asks which results a product file promises and which results a technical file accounts for. Start from either side, even when a file has no counterpart.

For files connected by a list or reference, make the following passes.
- **From the product file's list.** The reader takes the product file's `technical-specs` front matter as the map and reads both sides. [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability) says which file holds that front matter.
- **For an entry that cites nothing back.** The reader takes each candidate the script lists, an entry naming a technical file that cites nothing in that product file. [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability) says which of two things such an entry is, and reading decides between them. This pass takes judgment, so it is easy to skip.
- **From the technical side.** The reader takes each candidate the script lists, a technical file referring to a section of a product file whose list does not name it. The finding is a file that builds one of that product file's capabilities and is missing from its list. A reference made in passing is no finding.

**Each result on its own.** Read the assigned technical text for each distinct result under [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical). Include a file that no product file lists. A match for one result can hide a second result, such as what survives a failure. Identify who relies on each result, under what conditions and where the product prose says what that party can expect. A heading, reference or list entry alone proves no coverage.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A person or external system relies on the result?, Product coverage

| A person or external system relies on the result? | Product coverage | What to check or report |
|---|---|---|
| false | - | No product promise is needed for this internal detail. |
| true | none | Identify the gap and where you looked for the promise. |
| true | partial | Check the links for the part covered. Name the missing part and where you looked for it. |
| true | complete | Check the links for the whole promise. |

**Claims about an existing application.** Check each side against the evidence under [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units). Distinguish an inaccurate description from a failure to meet an agreed requirement. Agreement between the files alone cannot verify either one.

For a disputed result, apply [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question). Check what is known, what supports the provisional answer and whether the dependency is visible from each affected claim under review, including a technical guarantee. Flag an assertion of settled intent that the evidence leaves open.

**What is no finding.** The two sides are meant to overlap, as [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical) explains. The finding is a side that has stopped doing its own job.
