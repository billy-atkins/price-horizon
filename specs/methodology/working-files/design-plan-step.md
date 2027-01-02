## Design Plan Step

Each step of a design's plan states where it changes the files, as [`§ Design Plan Step § What a Step Rests On`](#what-a-step-rests-on) has it. It states what its change achieves, as [`§ Design Plan Step § Step Objective`](#step-objective) has an Objective state it. During application record newly discovered necessary work under [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing). The text or the code a step asks for is written at the apply, from its Objectives ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)). For some places the step also carries a Draft of that text or code, as [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has one owed. A step reaches as many files as its change does.

A design plan step is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). A design's steps sit in its record section of that type:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Plan Steps \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the step's slug, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), by which a field names it and a reference to the record names it |
| What | false | true | | text | where the step changes and creates: each area it changes, and each directory it creates a file or folder under, named as [`§ Design Plan Step § What a Step Rests On`](#what-a-step-rests-on) has a What name them |
| Why | false | true | | text | why the step is needed, as [`§ Design Plan Step § What a Step Rests On`](#what-a-step-rests-on) has a Why written |
| Depends On Steps | false | true | | text | the steps it builds on, a list, one step's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name a step, or `none` |
| Drafts | false | where [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has the step owe one | | a list of [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft) | the means its builder works out for the change its Objectives reach, a Draft for each place it drafts |
| Objectives | false | true | | a list of [`§ Design Plan Step § Step Objective`](#step-objective) | the states the applied work holds once the step is applied, one to an Objective |

### What a Step Rests On

A step's What names each area the step changes, as a place. Each such place rests on the evidence [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area) has a place a step changes need, a verdict of its own or one it inherits. A place read only to confirm the builder's understanding is never one. The What also names each directory the step creates a file or folder under, by its path ending in a slash, the project's root written `./`. Such a directory is no area. It holds no text to assess, so it rests on no Assessed Area and answers for none. The What names no file or folder the design creates.

Within the areas it names, the step's change is written whole, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](/specs/methodology/design-workflow/design-refactor-refine.md#a-rule-written-whole) has a rule written whole. The step's Why holds only why the step is needed. Where a Draft of the step takes a wider unit than the items the step changes, the Why also says which change requires that unit. The step serves the goals its Objectives name.

Read and build each step after the steps in its Depends On Steps. Its Objectives state the outcomes it achieves, each written as [`§ Design Plan Step § Step Objective`](#step-objective) has an Objective written.

### Step Objective

A step Objective is an Objective ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)). It states the outcome its step achieves toward the goals it names. A step Objective's outcome need not be a change. A goal's outcome always is one ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)).

An Objective states its outcome by its meaning, never the work to reach the outcome or the means carrying it out. It holds no construct, no table and no row. It quotes no wording and fixes no name the apply writes, so text carrying the same outcome in other words or under another name meets it. A wording or a name the user chose as the outcome itself is the one exception. The Objective quotes it as the steer gives it ([`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)). An Objective never names a file or folder the design creates. A name for one that came up as the design was shaped guides the apply and binds nothing. An Objective names no place in a file. It says by its meaning what its outcome concerns. It cites the canon's home for each rule it relies on and leaves as it is, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has the design cite it. Such a citation names no place its outcome is placed at.

An Objective states its outcome at the grain of what its step decides, never at the grain of the text carrying it. It is written too specifically where it lists the edits its step makes: the passages the step rewrites, the sentences it keeps or the clauses it adds. Such a list is a second draft of the text. It fails as an Objective stating a means fails.

A part of the design plan may already make a decision within the areas the step's What names. The apply writes that decision as that part makes it, whether or not the step's Objectives state it, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has such writing change no step. Every other decision the step's Objectives leave unstated stands as it is. Only the text carrying that decision is the apply's to rewrite. The Objective the canon keeps for every step ([`specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective`](/specs/methodology/working-files/design-document/standing-objective.md#the-standing-objective)) is never listed in the step.

The means are the text, the names it writes and each construct. The builder writes them at the apply, as [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply) has the writing done. The builder writes them from the step, its Objectives and the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)), and consults no other statement of the design's places. Each construct's form is chosen there by [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which). So a step's Objectives freeze the outcomes they state, whatever the design's Scope. They never freeze the text carrying those outcomes. A tactical fix writes only what the design plan already decides, so it lies in the applied work, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places it.

A step Objective is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). A step's Objectives sit in its Objectives field:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Step Objectives \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the Objective's slug, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), by which a field names it |
| Goals | false | true | | text | the goals the Objective serves, a list, one goal's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name a goal |
| Upholds Frame Outcomes | false | true | | text | the Frame Outcomes the Objective upholds, a list, one Frame Outcome's Name to an item, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § Names Within a Design`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#names-within-a-design) has a field name one |
| State | false | true | | text | the state the applied work holds once the step is applied, written as this section has an Objective's text written |

#### Check Reference

[`specs/methodology/rule-checks/step-objective.md § Step Objective`](/specs/methodology/rule-checks/step-objective.md#step-objective)

### Design Plan Step Draft

A Draft shows one way to meet a step's Objectives, for the design's reviewers to read. The builder revises the Draft with its step. The builder validates and stamps the Draft with the plan ([`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)). A Draft binds nothing. At apply, the builder consults the Draft as a starting point and chooses the means that meet the step's Objectives in the files as they stand. The post-apply reviewer judges the applied work against those Objectives ([`§ Design Plan Step § Step Objective`](#step-objective)). The post-apply reviewer never reads the Draft. No auditor reads it either, since [`specs/methodology/design-workflow/designs-reviews.md § A Design's Reviews`](/specs/methodology/design-workflow/designs-reviews.md#a-designs-reviews) has no audit read a design.

The builder reads the proposed means verbatim under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Self-Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-self-review). The independent reviewer reads them verbatim after the plan passes its structural checks ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Independent Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-independent-review)). Each Draft shows one place. A step owes Drafts in a design changing the specs and in one changing code alike, as [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has it. The Draft need not cite the place it represents. For each rule it relies on and leaves unchanged, it cites the rule's home as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) requires.

A Draft's Place is a Spec of Record address in the files as the Drafts of the steps before it leave them, before any Draft of its own step stands. A section its step retitles is named by the title those files hold. A place its step creates is named by the path it will stand at. The files the first step's Drafts start from are those [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's References Read`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#what-a-designs-references-read) has any other part of the design read. No order among a step's Drafts changes where one stands.

A Draft's Snippet refers to the files as its own step's Drafts and those of the steps before it leave them. A heading its own step's Drafts create resolves. So one step may draft a new section, the separately recorded check it cites and the records referring to that check. A heading only a later step's Drafts create resolves nowhere. The design script's `--check-cited-headings` and `--check-design` read each Draft's references in those files, which [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands) has the script build.

A Draft is a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)). A step's Drafts sit in its Drafts field:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Plan Step Drafts \
**Reference Key:** Place

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Place | true | true | | text | the full Spec of Record address of the place the Draft changes within its step's What: a file, section or independently keyed item of a keyed non-logic construct, as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) identifies it |
| Operation | false | where Place is the Spec of Record address of a keyed item | | "add", "replace", "remove" | the change the reviewer will see for this key. The operation and Snippet follow [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations`](#keyed-item-operations). |
| Snippet | false | unless Operation is "remove" | | text | one fenced block naming its language. Markdown holds the unit [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place § A Draft's Unit`](#a-drafts-unit) assigns. Code holds the contract or the algorithm the step would write in the file its Place names. |

The builder reads the Draft's Place under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Reading Fresh`](/specs/methodology/design-workflow/design-refactor-refine.md#reading-fresh). It drafts the resulting text at the unit [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place § A Draft's Unit`](#a-drafts-unit) selects. A Draft proposing a change of identity shows the old key removed and the proposed key added. A whole-file Draft includes its sections. A section Draft includes its heading and own text up to the next heading. For a difficult section under a missing routine parent in a standing file, name the parent in What. The script supplies its heading for context. For a new file name the creation directory in What. Describe the intended file in the step. Draft a parent only when it earns a Draft in its own right.

Before review, the builder checks the Drafts against the Objectives. The design script reports the problems [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks [Check: Drafts]`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has it find. The builder takes each in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, and settles it before review.

#### When a Draft Earns Its Place

Consider each distinct decision across the plan. A Draft lets the builder work out an uncertain solution in writing. It also lets the builder during self-review and the independent reviewer test a choice they could not judge from the Objectives alone. Decide whether the choice needs a Draft before selecting its unit under [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place § A Draft's Unit`](#a-drafts-unit).
- **Routine or derived?** A direct edit, straightforward code, a repeated use of a settled choice or a summary drawn from the applied files. List affected indexes and architecture overviews in What. Leave their contents, individual rows included, to the apply. Judge any unsettled interaction separately.
- **Needs exploration?** The builder needs to work through complex logic or uncertainty to establish a workable solution.
- **Needs demonstration?** Either review needs a concrete case to judge correctness or feasibility in light of the decisions already shown.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Routine or derived?, Needs exploration?, Needs demonstration?

| Routine or derived? | Needs exploration? | Needs demonstration? | Owes a Draft? |
|---|---|---|---|
| true | - | - | false |
| false | true | - | true |
| false | false | true | true |
| false | false | false | false |

Show a decision once. Use the smallest complete unit that exposes its interactions. Keep each case whose removal could hide a risk or change an answer. Neither a change's size nor the number of constructs it affects decides whether to draft it.

##### A Draft's Unit

The unit is what the Draft shows whole. Where a complete file or section is already owed, it includes every affected item within its own text. Its items require no separate Drafts. The unit a change owes its Draft at is decided by the change's answers to the questions:
- **Kind of place.** Whether the place changed holds text or code.
- **Whole text file owed?** Whether the decision can be judged only from the file as a whole. Creating a file alone imposes no such need.
- **Confined to independently keyed non-logic items?** Whether every changed item is independently identified under [`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct), and none is owned by a logic construct. [`specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs`](/specs/methodology/modeling-constructs.md#logic-constructs) names those. The answer is false for a change to a construct's definition.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Kind of place, Whole text file owed?, Confined to independently keyed non-logic items? \
**Input Values:**
  - Kind of place: "text", "code"

| Kind of place | Whole text file owed? | Confined to independently keyed non-logic items? | Owes |
|---|---|---|---|
| "code" | - | - | the logic needed to test the choice in the file its Place names |
| "text" | true | - | the complete file needed to test that decision |
| "text" | false | true | each item needed to test the choice, named by its complete declared key |
| "text" | false | false | the holding section's own text, including unkeyed collections, section structure and logic constructs |

A Draft of an item holds every value the item owns, nested examples among them. An edit elsewhere in the file is no reason to include an item the change leaves alone. A change to every item of a collection is still confined to its items, since it leaves the collection's definition and its section's structure as they were.

Take a failed operation in under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). Determine whether the submitted key, its declaration or the operation is at fault. Correct a demonstrated input error. For an unsupported operation, report the target key, intended change and reason for failure. Leave the operation unresolved until it can be addressed at the unit the table assigns.

#### Where a Draft Stands

The design script places a step's Drafts together in the files the earlier steps' Drafts leave. The files so made are the step's resulting files, and the script checks them before it reads the next step. A keyed Place follows the decision in [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations`](#keyed-item-operations). For a file or section Draft, placement starts from the files its Place is an address in, as set under [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft). Drafts of places those files hold are placed first. Drafts of new places follow. A new parent is placed before the sections beneath it. Where each Draft stands is decided by its answers to the questions:
- **Within its What?** The Place lies within its step's What, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has a Place checked.
- **Text?** The Snippet's fenced block names `markdown`.
- **A section?** The Place is the Spec of Record address of a section, a heading after its file.
- **Its own text alone?** The Snippet holds one heading, its first line, and no other.
- **Held by the files?** The Place's Spec of Record address names a place standing in the files, as they are or as the Drafts of the steps before it leave them.
- **Its parent stands?** The parent of a section is the section or file its Spec of Record address names once its last title is dropped. The parent stands where the files hold it as the Drafts of the steps before it leave them, where another Draft of its step stands for it, or where the step names the missing parent in What. For a new file use an empty file. For a named section use its heading and any missing ancestor headings. These supply context only and commit the builder to no wording.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Within its What?, Text?, A section?, Its own text alone?, Held by the files?, Its parent stands?

| Within its What? | Text? | A section? | Its own text alone? | Held by the files? | Its parent stands? | Stands |
|---|---|---|---|---|---|---|
| false | - | - | - | - | - | nowhere, a problem of its step |
| true | false | - | - | - | - | in no file |
| true | true | true | false | - | - | nowhere, a problem of its step |
| true | true | true | true | true | - | in place of that section's own text |
| true | true | true | true | false | true | after the last section beneath its parent, as its step's Drafts leave that parent |
| true | true | true | true | false | false | nowhere, a problem of its step |
| true | true | false | - | true | - | in place of that file, whole |
| true | true | false | - | false | - | as a new file at that path |

**What is checked.** Where the step changes a keyed collection, each check reads the complete collection the resulting files hold. An item, section or file Draft may change the targets references can name. The script then compares the references to those targets before and after the step. A reference repaired in the same step is read in the resulting files. A whole-file Draft drops each section it leaves out. No other Draft drops one. So a section the apply will remove still stands in the resulting files, unless a whole-file Draft leaves it out. Each worked example is read with the declarations its own block holds in the resulting files. No form template is read for a construct, a record or a field, as [`specs/methodology/modeling-constructs.md § Purpose`](/specs/methodology/modeling-constructs.md#purpose) has it.

##### Findings of a Step

Compare the cause and identity of each finding before and after the step. A surviving reference whose target the step removes is a new problem even in another file.
- **New?** No matching occurrence remains in the earlier files.
- **In the Snippet?** The finding stands on a line supplied by the Draft.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** New?, In the Snippet?

| New? | In the Snippet? | Belongs to the step? |
|---|---|---|
| true | - | true |
| false | true | true |
| false | false | false |

**A replacement that changes nothing.** The script checks for one apart from placing the Draft. It compares each keyed replacement with the complete item before the step, ignoring only surrounding blank lines and line-ending convention. It reports an identical replacement at its Place. It places that replacement all the same, so the resulting files are checked whole.

##### Application Migration

A step may change the pair of words a construct writes a yes or no decision in, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks § A Changed Decision Convention`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-changed-decision-convention) has a Draft change one. Application files written in the earlier words then break the construct's form. For each new finding, the design script reads the files before the step twice, once under the words then in force and once under the proposed words alone. Each occurrence the reading under the proposed words adds is counted once, and answers for one new finding. How a new finding is treated is decided by its answers to the questions:
- **Research excluded?** Whether the user has not chosen to have the canon design's research read the application, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Goals and the Frame § The Sweep's Bound`](/specs/methodology/design-workflow/design-refactor-refine.md#the-sweeps-bound) has the choice made.
- **Unchanged application file?** Whether the finding lies in an application file the step leaves untouched.
- **Spelling alone?** Whether an occurrence the reading under the proposed words adds, and no other new finding has taken, has the finding's rule, file, message and source line.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Research excluded?, Unchanged application file?, Spelling alone?

| Research excluded? | Unchanged application file? | Spelling alone? | Treatment |
|---|---|---|---|
| false | - | - | report against the step |
| true | false | - | report against the step |
| true | true | false | report against the step |
| true | true | true | report separately as application migration work and continue |

##### Wider Draft Review

A file or section Draft may change nothing but keyed items, which keyed item Drafts would show alone. This section decides whether the design script reports a file or section Draft for that. The script compares each independently keyed non-logic collection in its own section before and after the step. The result is one of:
- `context`: the change needs the section's complete text, so nothing is reported.
- `report place`: the script reports the Draft's Place.
- `report place and keys`: the script reports the Draft's Place and every unchanged item the Draft contains.

A change in another section gives this one no need of its complete text, as [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place § A Draft's Unit`](#a-drafts-unit) has it. The result is decided for each collection by its answers to the questions:
- **Same owner?** Whether the collection stood under the same owner, with the same declaration, before the step. The answer is false where its file or its owner is new.
- **Same structure?** Whether the section's text outside the items is the same, ignoring surrounding blank lines.
- **Same surviving order?** Whether the keys standing both before and after the step keep their order.
- **Repeats unchanged items?** Whether the Draft holds an item as it stood before the step, compared as [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands) has a replacement compared.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same owner?, Same structure?, Same surviving order?, Repeats unchanged items?

| Same owner? | Same structure? | Same surviving order? | Repeats unchanged items? | Result |
|---|---|---|---|---|
| false | - | - | - | context |
| true | false | - | - | context |
| true | true | false | - | context |
| true | true | true | false | report place |
| true | true | true | true | report place and keys |

##### Keyed Item Operations

The design script resolves a keyed Draft's Place against one eligible collection as it stands before the step. A Place whose key is incomplete is a problem of its step and is not placed. So is a Place several owners could hold, and a Draft that overlaps another of its step. What placing any other keyed Draft does is decided by its answers to the questions:
- **Operation.** The operation the Draft gives.
- **Match count.** The number of existing items with the Place's key.
- **Snippet.** Complete where it holds exactly one valid item whose entire key matches the Place, absent where the Draft holds none, and invalid otherwise.

A replacement can be complete and still change nothing. [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands) has that checked apart from placement.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Operation, Match count, Snippet \
**Input Values:**
  - Operation: "add", "replace", "remove"
  - Match count: "zero", "one", "many"
  - Snippet: "complete", "absent", "invalid"

| Operation | Match count | Snippet | Result |
|---|---|---|---|
| "add" | "zero" | "complete" | addition |
| "replace" | "one" | "complete" | replacement |
| "remove" | "one" | "absent" | removal |
| "add" | "one", "many" | - | invalid |
| "add" | "zero" | "absent", "invalid" | invalid |
| "replace", "remove" | "zero", "many" | - | invalid |
| "replace" | "one" | "absent", "invalid" | invalid |
| "remove" | "one" | "complete", "invalid" | invalid |

The design script resolves annotations from untouched code and from code Snippets against the resulting files. A partial code Snippet leaves the rest of its file unspecified.

##### Fixture References in a Draft

The design script classifies each reference of a step's resulting files before resolving it. Whether it resolves a reference against the project is decided by the reference's answers to the questions:
- **Reference location.** Whether the reference stands in a fixture Snippet, in a description of the fixtures' index, or elsewhere. A fixture Snippet is the input of a well-formed record as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture`](/specs/methodology/skills/authoring-a-skill.md#test-fixture) defines it. The index lists each fixture file with a description, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § Fixture`](/specs/methodology/skills/authoring-a-skill.md#fixture) has it.
- **Matches the listed fixture?** Whether the fixture file listed beside the description, as the step leaves it, holds the same reference in a fixture Snippet.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Reference location, Matches the listed fixture? \
**Input Values:**
  - Reference location: "fixture Snippet", "fixture index description", "elsewhere"

| Reference location | Matches the listed fixture? | Resolve against the project? |
|---|---|---|
| "fixture Snippet" | - | false |
| "fixture index description" | true | false |
| "fixture index description" | false | true |
| "elsewhere" | - | true |

#### Check Reference

[`specs/methodology/rule-checks/design-plan-step-draft.md § Design Plan Step Draft`](/specs/methodology/rule-checks/design-plan-step-draft.md#design-plan-step-draft)
