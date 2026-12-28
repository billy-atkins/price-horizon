## Titling a Heading

A heading's title is a stable slug for whatever the section covers, not prose to be refined later. Every citation depends on that exact text. A title chosen well the first time keeps a citation from ever needing to change. If a title does change, every citation naming it is updated in the same edit. A citation left naming the old title is broken until it is updated.

A numbered heading, or one counting its children, is the heading case of [`specs/methodology/spec-style/ordinals-and-counts.md § Ordinals and Counts`](/specs/methodology/spec-style/ordinals-and-counts.md#ordinals-and-counts). A heading pays for a number twice. Its title is also the text of every citation naming it. Renumbering sections, or retitling one whose count went stale, changes those citations as well.

**When a paragraph becomes a heading.** A paragraph that is, or needs to be, a citation's target is authored as a child heading. A bold lead-in ([`specs/methodology/spec-style/markdown.md § Bold Lead-ins`](/specs/methodology/spec-style/markdown.md#bold-lead-ins)) has none of the guarantees a heading carries, starting with enforced uniqueness. It has no citation form either ([`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation)). The child heading gets every rule this section sets, and needs no workaround. Entries of one kind take no heading each. They are a table's rows or a type's records, as [`specs/methodology/modeling-constructs.md § When to Use Which § A Table's Construct`](/specs/methodology/modeling-constructs.md#a-tables-construct) decides, and each is cited by its key.

Each rule a title meets, with its form:

**Reference Key:** Rule \
**Required:** Form

| Rule | Form | Why |
|---|---|---|
| No `§` in the heading itself | See example [`§ Titling a Heading § Example of a reserved section sign in a heading`](#example-of-a-reserved-section-sign-in-a-heading). See example [`§ Titling a Heading § Example of naming the vision section`](#example-of-naming-the-vision-section). | |
| No opening square bracket in the heading itself | See example [`§ Titling a Heading § Example of a reserved part selector in a heading`](#example-of-a-reserved-part-selector-in-a-heading). See example [`§ Titling a Heading § Example of naming the timeout section`](#example-of-naming-the-timeout-section). | a citation opens a part's key with it |
| Unique among headings sharing its parent, a top-level heading's parent being its file | two headings under different parents may share a title | |

### Example of a reserved section sign in a heading

#### Example Introductions

**Records:**
  - **Name:** reserved-section-sign \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** A heading can be named unambiguously in a citation. \
    **Warning Sign:** The section sign occurs inside the heading text. \
    **Consequence:** A citation using the section sign cannot identify the intended heading unambiguously.

#### Specimen

The proposed heading is `## § Vision`.

### Example of naming the vision section

#### Example Introductions

**Records:**
  - **Name:** vision-heading \
    **Purpose:** Example to follow \
    **Expected Behavior:** A reader can cite the section by its title.

#### Specimen

The section heading is `## Vision`.

### Example of a reserved part selector in a heading

#### Example Introductions

**Records:**
  - **Name:** reserved-part-selector \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** A heading identifies a section independently of a selector for a part of that section. \
    **Warning Sign:** The opening bracket introduces a part selector in citation syntax. \
    **Consequence:** A reference can be read as addressing a part instead of the section.

#### Specimen

The proposed heading is `## Session Timeout [draft]`.

### Example of naming the timeout section

#### Example Introductions

**Records:**
  - **Name:** session-timeout-heading \
    **Purpose:** Example to follow \
    **Expected Behavior:** The title identifies the section without suggesting a part selector.

#### Specimen

The section heading is `## Session Timeout`.
