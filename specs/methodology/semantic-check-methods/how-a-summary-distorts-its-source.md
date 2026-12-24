## How a Summary Distorts Its Source

A summary shortens its source. Each clause that turns a paragraph into a phrase can say something the source does not. An overview has to shorten, as [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) has an `architecture.md` describe its tree in its own words. A diagram shortens too, and so does a passage that says in its own words what another section states. The ways shortening goes wrong, the most common first:
- **A dropped condition that mattered.** See example [`§ How a Summary Distorts Its Source § Example of a comparison that drops a condition`](#example-of-a-comparison-that-drops-a-condition).
- **A default turned into the only way.** See example [`§ How a Summary Distorts Its Source § Example of a summary that erases an alternative`](#example-of-a-summary-that-erases-an-alternative).
- **A count given where the source lists.** See example [`§ How a Summary Distorts Its Source § Example of a summary that closes an open list`](#example-of-a-summary-that-closes-an-open-list).
- **A reference left pointing at nothing.** See example [`§ How a Summary Distorts Its Source § Example of a comparison with a missing reference`](#example-of-a-comparison-with-a-missing-reference).

The reader takes each clause of the summary with its source open, as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has a passage read beside its source. What did the source say that the clause does not? Does the difference change what a reader concludes?

[`specs/methodology/semantic-check-methods/directory-summary-currency.md § Directory Summary Currency`](/specs/methodology/semantic-check-methods/directory-summary-currency.md#directory-summary-currency) reads a directory's summary for these faults. [`specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`](/specs/methodology/semantic-check-methods/diagram-currency.md#diagram-currency) reads a diagram for them. [`specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md § Whether the Home Holds the Fact`](/specs/methodology/semantic-check-methods/whether-the-home-holds-the-fact.md#whether-the-home-holds-the-fact) reads a citing passage for them, where the passage says in its own words what the cited section states. The other checks compare no two versions of one passage, so they do not read for them.

### Example of a comparison that drops a condition

#### Example Introductions

**Records:**
  - **Name:** summary-drops-condition \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The shortened claim retains the condition limiting its source. \
    **Warning Sign:** The restriction on carrying X disappears. \
    **Consequence:** The summary promises a case the source excludes.

#### Specimen

The source describes a capability that works "though never carrying X". The summary says it works.

### Example of a summary that erases an alternative

#### Example Introductions

**Records:**
  - **Name:** summary-erases-alternative \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The reader can distinguish the default path from other available paths. \
    **Warning Sign:** An alternative allowed in the source disappears. \
    **Consequence:** The reader can mistake a default for the only permitted path.

#### Specimen

The source calls one path the default. The summary says it is how the thing works.

### Example of a summary that closes an open list

#### Example Introductions

**Records:**
  - **Name:** summary-closes-list \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** The summary preserves the range of behaviors its source admits. \
    **Warning Sign:** The count presents a partial list as exhaustive. \
    **Consequence:** The third behavior disappears from the reader's understanding.

#### Specimen

The source names two behaviors and points to a third elsewhere. The summary calls them "two ways".

### Example of a comparison with a missing reference

#### Example Introductions

**Records:**
  - **Name:** summary-orphaned-reference \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** A comparison identifies the reference quantity. \
    **Warning Sign:** The comparison refers to an unidentified window. \
    **Consequence:** The reader cannot determine the interval being compared.

#### Specimen

The shortened text keeps "than that window allows" after removing the clause that named the window.
