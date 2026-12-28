## Acceptance Scenarios

A product capability's spec gets acceptance scenarios in Gherkin form ([`specs/methodology/external-references.md § External References [Name: Gherkin]`](/specs/methodology/external-references.md#external-references)). The scenarios sit inside that capability's own section, never in a separate scenarios file. A capability laid out as a file unit therefore carries them into its own file ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)). This applies to every product capability with its own section in a product spec file, whether or not it already has a scenario block.

**Reference Key:** Rule \
**Required:** Form

| Rule | Form |
|---|---|
| Where they live | under a child heading titled `Test Scenarios`, one level below the capability's own heading, whatever level that is |
| What the section holds | a single fenced code block tagged `gherkin`, containing every scenario for that capability |
| Syntax | literal Gherkin scenarios, not prose formatted to resemble them |
| Opening line | the first `Scenario:`, with no `Feature:` line before it ([`§ Acceptance Scenarios [Gherkin Elements.Gherkin: Feature]`](#acceptance-scenarios)) |
| A scenario's steps | at least one `Given`, `When` and `Then` step after each `Scenario:`. An `And` step may continue any of them |
| Individual scenarios | given no heading of their own. A citation names the whole `Test Scenarios` section |

The title is the same every time and does not restate the capability, because the capability's heading is already the parent every citation carries. A repeated title lets a reader or a search recognize the pattern once and rely on it everywhere.

**Why a fenced block.** The specs are the authoritative source that code and its tests are written against and checked back against. Whoever writes that code parses a fenced block rather than transcribing prose by hand. A JSON payload or a config file would be fenced rather than described in sentences, for the same reason. Fencing makes a scenario precise and stable to cite. It does not make the scenario executable on its own. An executable copy generated into application code is a test that cites the capability's `Test Scenarios` section ([`specs/methodology/code.md § Tests`](/specs/methodology/code.md#tests)), not a separately maintained copy that drifts from it.

**A step's values.** A scenario's `Given` and `When` steps use a named entity, a real date, a stated amount. A step written in the abstract proves nothing a reader could check.

**A scenario's actor.** A `Given` names its actor by the exact role name the product specs define, never an informal stand-in. If a scenario needs an actor that no defined role names, the roles are what is incomplete. Define the role first, as a real decision about the access model, then write the scenario against it.

**What the mapping means.** A scenario and its steps are written as Gherkin writes them. Gherkin has a scenario stand within a Feature. The section of the capability takes the Feature's place. Gherkin's element the canon leaves unwritten, as [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard`](/specs/methodology/sourcing-and-citation/external-reference.md#a-mapping-onto-a-standard) has a mapping written:

**Table Name:** Gherkin Elements \
**Reference Key:** Gherkin \
**Required:** Section, Treatment

| Gherkin | Section | Treatment | Departs For | Why |
|---|---|---|---|---|
| Feature | the grammar's `Feature` rule | not written: a scenario stands under its capability's own heading | the canon's form | the heading already names the capability, so a `Feature:` line would name it twice |

## Deciding What to Write

A capability's own section is the only source for its scenarios. Another file's prose about the same subject is never a source, and neither is an invented case.

### Scenarios a Capability Owes

The scenarios a capability's own section owes, one for each claim the section states:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A guardrail?

| A guardrail? | The scenario proves |
|---|---|
| false | that one concrete case reaches the outcome the claim promises |
| true | that the guardrail triggers in place of the promise |

A guardrail is a stated boundary, exception or fallback, or a stated "instead of" clause. A promise is any other claim the section states, such as "the output includes X" or "the system does Y."

When a scenario goes beyond its source under [`§ Deciding What to Write`](#deciding-what-to-write), check the case before expanding the prose. Correct or remove a mistaken example. If a supported claim is missing, correct the governing prose first and bring the scenario into line.

For current behavior, the starting conditions and concrete values must be attainable in the stated environment. Verify that the action can be attempted and the effective settings and reachable path produce the stated result, including a failure or partial effect. For an unmet requirement, apply [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical). A scenario for it cannot establish current delivery.

A scenario can illustrate an observed fact without deciding whether the result is right. Show any reliance on a provisional answer in the governing claim under [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question). Cover each claim that holds independently.

A guarantee stated only in a cross-cutting file, rather than in one capability's own section, gets no scenario under that capability. It gets one only where the section stating it is a capability of its own, and then in that section's `Test Scenarios`.

**A cross-cutting capability.** A capability may be available within other capabilities, as an export is available within each report. It may state a promise or a boundary for each of several choices it offers, as an export does for each file format. Each choice's promise or boundary is a claim of its own. Such a capability may act on a result that already exists. Its `Given` then states that result, and its `When` acts on it.

## Keeping a Scenario and Its Prose in Sync

An author edits a capability's stated promises or guardrails and that capability's scenarios in the same pass. A promise that changes while its scenario does not, or a scenario left behind after the promise it tested was removed, is the drift this convention prevents.

## Why a Scenario Is Not a Modeling Construct

A Gherkin scenario is not one of the approved constructs ([`specs/methodology/modeling-constructs.md`](/specs/methodology/modeling-constructs.md)) and does not belong among them. It never stands in for a construct the section owes.

Each of those constructs is checked for what prose would leave out, as each construct's definition lists ([`specs/methodology/modeling-constructs.md § Constructs`](/specs/methodology/modeling-constructs.md#constructs)). The check often runs across a space of branches, rows or states that is combinatorial or unbounded until the construct enumerates it. A scenario checks something narrower. It is a coverage checklist against one section's list of promises and guardrails, a list already finite and already written. It is not a proof that no branch of some larger space was missed.

A scenario is closer in spirit to a white-box harness that exercises one internal mechanism. But the two are parallel, independent checks, and neither ranks above the other. Such a harness checks that one internal mechanism fires correctly. A scenario checks that a capability delivers what it promises, whichever mechanism produced it. Neither cites the other. The harness is the product's code, which [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) sets apart from the specs. So keeping the two in agreement when a mechanism changes is the harness's concern.
