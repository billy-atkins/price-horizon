## Open Question

Identify the owning area under [`§ Open Question § Where a Question Belongs`](#where-a-question-belongs).

Within the owning area, use the lowest altitude covering the question's impacts under [`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`](/specs/methodology/sourcing-and-citation/one-home-per-fact.md#one-home-per-fact). The owning file must be able to refer to every section its Impacts names under [`specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed`](/specs/methodology/sourcing-and-citation/which-references-are-allowed.md#which-references-are-allowed).

Open Question is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). Its records stand in the file's last top-level section, after the settled content they qualify.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Open Questions \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | a short name for what is undecided |
| Open Question | true | true | | text | what is undecided, asked as a question |
| Provisional Answer | false | true | | text | what the specs rely on until it is settled, stated as settled prose would state it |
| Impacts | false | true | | text | each dependency the owning file can refer to, with a reference to its section. Dependencies the file cannot refer to are traced by incoming citations. Where that section holds more, the reference is to the part of a construct that relies on it ([`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct)). A data field that relies on it is named by what it says beside the reference to its section |

Establish what the application does under [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical) before deciding what remains open.

**Suspected defects.** When the result is known but appears wrong, the open question is what should happen. This applies whether the code conflicts with itself or with what the author expected. Identify the decision or guarantee at risk. The Provisional Answer is the behavior as built. The answer may refer to the observed fact in its own section. Extend an existing question when the same doubt affects another claim. A surprising result alone establishes no deliberate choice or rationale under [`specs/methodology/spec-placement/design-decision.md § Design Decision`](/specs/methodology/spec-placement/design-decision.md#design-decision).

**Dependencies.** State the provisional answer only in the record. A dependent passage states what holds independently, including the observed facts. Wherever reliance on the answer would imply agreement, cite the record where the citation is allowed. For a question affecting both sides, the product record names the affected product claims. Technical passages that rely on the answer cite the relevant product section and the question. The product record needs no reference to technical content.

**Settlement.** A review may leave the question open. When the user decides, follow both Impacts and incoming citations, including those from the technical side. Write the decision where needed, replacing references to the record. Remove the record and any record section it leaves empty. A decision to change the behavior creates no evidence that the change has shipped.

### Where a Question Belongs

Choose the area by what the answer would settle, including any product promise that a technical choice depends on.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Subject of the question

| Subject of the question | Owning area |
|---|---|
| "Product promise alone", "Product promise with technical dependencies" | product specs |
| Internal mechanism alone | technical specs |
| Methodology | methodology |
