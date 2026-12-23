## Design Plan Step

Each step of a design's plan states what it changes and, in its Objectives, the state the applied work holds once it is changed. The text or the code that brings the state about is written at the apply, from the Objectives ([`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)). A step carries a Draft of that means for each place where [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has one owed, worked out before the apply for its reviewers to read, which binds nothing ([`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft)). A step reaches as many files as its change does. Its What names each standing place it changes and each directory it creates a file or folder under, so the steps' What is a design's one statement of where it changes and creates, and no step's What or Objective names a file or folder the design creates ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)). A Draft's Place, which binds nothing, names the one place its Draft stands for, which may be a file or a section its step creates ([`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft)).

A design's steps sit in its record section of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Plan Steps \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the step's slug, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), by which a field names it and the record cites it |
| What | false | true | | text | where the step changes and creates: each area it changes, and each directory it creates a file or folder under, named as [`§ Design Plan Step § What a Step Rests On`](#what-a-step-rests-on) has a What name them |
| Why | false | true | | text | why the step is needed |
| Depends On Steps | false | true | | text | the steps it builds on, a list, one step's Name to an item, as [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) has a field name a step, or `none` |
| Drafts | false | where [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has the step owe one | | a list of [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft) | the means its builder works out for the change its Objectives reach, a Draft for each place it drafts |
| Objectives | false | true | | a list of [`§ Design Plan Step § Step Objective`](#step-objective) | the states the applied work holds once the step is applied |

### What a Step Rests On

A step's What names each area the step changes, as a place. Each such place is an area the frame's Assessed Areas ([`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area)) hold with an Impact holding `changes`, never a place read only to confirm the builder's understanding. Beside its places, the What names each directory the step creates a file or folder under, by its path ending in a slash, the project's root written `./`. Such a directory is no area: it holds no text to assess, so it rests on no Assessed Area and answers for none. Within the areas it names, the step's change is written whole, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § A Rule Written Whole`](/specs/methodology/design-workflow/design-refactor-refine.md#a-rule-written-whole) has a rule written whole. Its Why holds why the step is needed alone, and the step serves the goals its Objectives name. A step names the steps it builds on in its Depends On Steps, and stands after each of them, so the steps are read and built in the order they build on each other. Its Objectives state the outcomes it achieves, each written as [`§ Design Plan Step § Step Objective`](#step-objective) has an Objective written.

### Step Objective

A report names a step Objective as [`specs/methodology/working-files/design-goal.md § Design Goal § Name Binding`](/specs/methodology/working-files/design-goal.md#name-binding) specifies. A step Objective is an Objective ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)): it states the outcome its step achieves toward the goals it names, by its meaning, held to the rule that a goal states only an outcome and never the means ([`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal)), and for the same reason, but not to the rule that a goal's outcome is a change. It never states the work to reach the outcome, nor the means carrying it out. It holds no construct, no table, no row and no quoted wording, but wording or a name the user chose as the outcome itself, quoted as the steer gives it ([`specs/methodology/working-files/steering-decision.md § Steering Decision § When a Steer Is Recorded`](/specs/methodology/working-files/steering-decision.md#when-a-steer-is-recorded)), and never the name of a file or folder the design creates, which guides the apply without freezing it even where the builder and the user talked it over as the design was shaped. It names no place in a file: it says by its meaning what its outcome concerns. It cites the canon's home for each rule it relies on and leaves as it is, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has the plan cite it, and such a citation names no place its outcome is placed at. It fixes no name the apply writes, so text carrying the same outcome under another name meets it. Each citation in a design names a heading its reader finds in the files as the citation reads them. A Draft's Place and its Snippet cite the files [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft) names for each. Every other part of a design cites the files as they stood before its apply. So it cites no heading its own apply or a dependency's has yet to write, and it goes on citing a heading its own apply removes or retitles. Until the design is applying, those are the files as they stand, or the last commit's while kept changes stand ([`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through § A Send-back`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#a-send-back)). While the design is applying, they are the durable files as the last commit held them, a working file, which no commit holds, read as it stands. Every reading of a design's citations reads them so, the design script's check of the headings a design cites among them, and none reports a heading the design's own apply removed or retitled.

An Objective states its outcome at the grain of what its step decides. It never states the outcome at the grain of the text carrying it. An Objective is written too specifically where one wording alone meets it, wording or a name the user chose aside. It is written too specifically, too, where it lists the edits its step makes: the passages the step rewrites, the sentences it keeps or the clauses it adds. Such an Objective is a second draft of the text. It fails as an Objective stating a means fails.

Within the areas the step's What names, a part of the design plan may already make a decision. The apply writes it as that part of the design plan decides it, whether or not the step's Objectives state it, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § What a Fix Changes`](/specs/methodology/design-workflow/flaws-and-fixes.md#what-a-fix-changes) has such writing change no step. Every other decision the step's Objectives leave unstated stands as it is. Only the text carrying that decision is the apply's to rewrite. So an Objective lists neither what stays in those areas nor how their text changes. The Objective the canon keeps for every step ([`specs/methodology/working-files/design-document/standing-objective.md § The Standing Objective`](/specs/methodology/working-files/design-document/standing-objective.md#the-standing-objective)) is never listed in the step.

The step's What names the places the step changes ([`§ Design Plan Step § What a Step Rests On`](#what-a-step-rests-on)). The builder writes the means at the apply: the text, the names it writes and each construct, whose form is chosen there by [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which). The builder writes them from the step, its Objectives and the steps' bound ([`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing)). It consults no other statement of the design's places. So a step's Objectives freeze the outcomes they state, whatever the design's Scope. They never freeze the text carrying those outcomes. A tactical fix writes only what the design plan already decides, so it lies in the applied work, as [`specs/methodology/design-workflow/flaws-and-fixes.md § Flaws and Fixes § Where a Finding Lies After the Apply`](/specs/methodology/design-workflow/flaws-and-fixes.md#where-a-finding-lies-after-the-apply) places it.

A step's Objectives sit in its Objectives field, records of this type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Step Objectives \
**Reference Key:** Name

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Name | true | true | | text | the Objective's slug, in kebab-case as a design document's Name is ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), by which a field names it |
| Goals | false | true | | text | the goals the Objective serves, a list, one goal's Name to an item, as [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) has a field name a goal |
| Upholds Frame Outcomes | false | true | | text | the Frame Outcomes the Objective upholds, a list, one Frame Outcome's Name to an item, as [`specs/methodology/working-files/design-goal.md § Design Goal`](/specs/methodology/working-files/design-goal.md#design-goal) has a field name one |
| State | false | true | | text | the state the applied work holds once the step is applied, written as this section has an Objective's text written |

#### Semantic Checks

**Records:**
  - **Name:** objective-serves-its-goals \
    **Tests:** each step Objective's State achieves something each goal its Goals names asks of the change, as this section has an Objective state the outcome its step achieves toward the goals it names \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per step Objective

  - **Name:** objective-states-an-outcome \
    **Tests:** each step Objective states the outcome its step achieves, by its meaning, at the grain of what its step decides, and never how the step is implemented: it fails where other text carrying the same outcome, in other wording, under another name or in another form, would leave it unmet, wording or a name the user chose aside, and where it lists the edits its step makes, as this section has an Objective written too specifically \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per step Objective

### Design Plan Step Draft

A Draft shows one way to meet a step's Objectives. While shaping the design, the builder revises the Draft with its step and validates and stamps it with the plan ([`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)). At apply, the builder consults the Draft as a starting point and chooses the means that meet the step's Objectives in the files as they stand. The post-apply reviewer judges the applied work against those Objectives ([`§ Design Plan Step § Step Objective`](#step-objective)). Neither the post-apply reviewer nor the auditor reads the Draft.

During design, the builder and the adversarial reviewer read the proposed means verbatim ([`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § The Adversarial Review`](/specs/methodology/design-workflow/design-refactor-refine.md#the-adversarial-review)). Each Draft shows one place. A step owes them in a design changing the specs and in one changing code alike, as [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has it. A Draft cites the canon's home for each rule it relies on and leaves as it is, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) has the plan cite it, the place it stands for aside.

A Draft's Place cites the files as the Drafts of the steps before it leave them, before any Draft of its own step stands. A section its step retitles is cited by the title the files hold, and a place its step creates by the path it will stand at. No order among a step's Drafts changes where one stands. Its Snippet cites the files as its own step's Drafts and those of the steps before it leave them. A heading its own step's Drafts create resolves, so a check can stand under a new section stating the rule it enforces, the records citing the check drafted in the same step. A heading only a later step's Drafts create resolves nowhere. The design script's `--check-cited-headings` and `--check-design` read a Draft's citations so, in the files [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands) reads each Draft in. The adversarial review judges the Drafts ([`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)).

A step's Drafts sit in its Drafts field, records of this type, a record type ([`specs/methodology/modeling-constructs.md § Constructs § Record Form`](/specs/methodology/modeling-constructs.md#record-form)):

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Design Plan Step Drafts \
**Reference Key:** Place

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Place | true | true | | text | the full citation of the place the Draft changes within its step's What: a file, section or independently cited item of a keyed non-logic construct, as [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation) identifies it |
| Operation | false | where Place cites a keyed item | | "add", "replace", "remove" | the change the reviewer will see for this key. The operation and Snippet follow [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations`](#keyed-item-operations). |
| Snippet | false | unless Operation is remove | | text | one fenced block naming its language. Markdown holds the whole file, the section's own text, or one complete item including values it owns. Code holds the means the step writes in the cited file, read for its spec annotations. |

The builder reads the cited place fresh and drafts its resulting text at the same unit. A Draft proposing a change of identity shows the old key removed and the proposed key added. A whole-file Draft includes its sections. A section Draft includes its heading and own text up to the next heading. A step creating a section drafts any missing parent too. Code Drafts show the contract or algorithm the step would write. The builder checks the Drafts against the Objectives and settles each problem the design script reports, taken in as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in, before review ([`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks)).

#### When a Draft Earns Its Place

Count the constructs a change creates or updates, including changes to their definitions, under [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which). Means are in doubt when a reviewer cannot judge them from the step's Objectives. Read the table for each distinct change. Where a complete file or section is already owed, it includes every affected item within its own text. Its items require no separate Drafts.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Hit Policy:** First \
**Conditions:** Changes a construct or its definition?, Means in doubt?, Kind of place, Whole text file owed?, Confined to independently keyed non-logic items? \
**Input Values:**
  - Kind of place: "text", "code"

**Why:** A change owing no Draft can also match a row for its kind of place. The first row settles whether to omit the Draft before the remaining rows select its unit.

| Changes a construct or its definition? | Means in doubt? | Kind of place | Whole text file owed? | Confined to independently keyed non-logic items? | Owes |
|---|---|---|---|---|---|
| false | false | - | - | - | no Draft |
| - | - | "code" | - | - | a Draft of the means in the cited file |
| - | - | "text" | true | - | the complete new or wholly rewritten file |
| - | - | "text" | false | true | one Draft per addition, changed item or removal, named by its complete declared key |
| - | - | "text" | false | false | the holding section's own text, including unkeyed collections, section structure and logic constructs |

For "Confined to independently keyed non-logic items?", every changed item must be independently identified under [`specs/methodology/modeling-constructs.md § Constructs § Keyed Construct`](/specs/methodology/modeling-constructs.md#keyed-construct). The owning construct must also lie outside [`specs/methodology/modeling-constructs.md § When to Use Which § Logic Constructs`](/specs/methodology/modeling-constructs.md#logic-constructs). A change to a construct's definition uses its definition section.

Preserve all values each affected item owns, including nested examples. An edit elsewhere in the file gives no reason to include unaffected siblings. Even a change to every item leaves the definition and structure independent. The step's Why explains which change requires a wider unit.

Take a failed operation in under [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback). Determine whether the submitted key, its declaration or the operation is at fault. Correct a demonstrated input error. For an unsupported operation, report the target key, intended change and reason for failure. Leave the operation unresolved until it can be addressed at the unit the table assigns.

#### Where a Draft Stands

The design script places each step's Drafts together in the files left by earlier steps. It checks the proposed result before reading the next step. A keyed Place follows the decision in [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands § Keyed Item Operations`](#keyed-item-operations). For a file or section Draft, placement starts from the files its Place cites under [`§ Design Plan Step § Design Plan Step Draft`](#design-plan-step-draft). A Draft of a place those files do not hold stands once its step's Drafts of the places they hold stand, and a parent its step creates stands before the sections beneath it. The conditions ask:
- **Within its What?** The Place lies within its step's What, as [`specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks`](/specs/methodology/working-files/design-document/design-documents-checks.md#a-design-documents-checks) has a Place checked.
- **Text?** The Snippet's fenced block names `markdown`.
- **A section?** The Place cites a section, a heading after its file.
- **Its own text alone?** The Snippet holds one heading, its first line, and no other.
- **Held by the files?** The files hold the place the Place cites, as they stand or as the Drafts of the steps before it leave them.
- **Its parent stands?** The place's parent, the section or the file its Place's citation names without its last title, is held by the files as the Drafts of the steps before it leave them, or another Draft of its step stands for it.

Where each Draft stands:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Within its What?, Text?, A section?, Its own text alone?, Held by the files?, Its parent stands?

| Within its What? | Text? | A section? | Its own text alone? | Held by the files? | Its parent stands? | Stands |
|---|---|---|---|---|---|---|
| false | - | - | - | - | - | nowhere, a problem of its step |
| true | false | - | - | - | - | in no file, its spec annotations read in the files as its own step's and the earlier steps' Drafts leave them |
| true | true | true | false | - | - | nowhere, a problem of its step |
| true | true | true | true | true | - | in place of that section's own text |
| true | true | true | true | false | true | after the last section beneath its parent, as its step's Drafts leave that parent |
| true | true | true | true | false | false | nowhere, a problem of its step |
| true | true | false | - | true | - | in place of that file, whole |
| true | true | false | - | false | - | as a new file at that path |

For every change to a keyed collection, each check reads the complete resulting collection. Compare incoming references whenever the available targets change, whether through an item, section or file Draft. A citation repaired in the same step is read in the combined result. A finding newly caused by the change belongs to that step wherever its evidence stands, including a surviving citation in another file whose target the step removes. Earlier problems outside the change are distinguished by their cause and identity across the two states. For local findings in file and section Drafts, retain the ordinary Snippet-line checks. A section removed at the apply stands until then.

Read each worked example with the declarations in its resulting block. Form templates hold placeholders and supply no records to check.

Check the review unit separately from placement. Compare each replacement with its complete item before the step, ignoring only surrounding blank lines and line-ending convention. Report an identical replacement at its Place. Keep it in the projection so the combined result is checked.

##### Application Migration

For each new finding, compare the earlier files under their original boolean spellings with the same files under only the proposed spellings. Count each additional occurrence once. A broken incoming citation still belongs to the step that removes its target. The conditions ask:
- **Research excluded?** The canon design leaves application research out.
- **Unchanged application file?** The finding lies in an application file the step leaves untouched.
- **Spelling alone?** An unmatched additional occurrence has the same rule, file, message and source line as the finding.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Research excluded?, Unchanged application file?, Spelling alone?

| Research excluded? | Unchanged application file? | Spelling alone? | Treatment |
|---|---|---|---|
| false | - | - | report against the step |
| true | false | - | report against the step |
| true | true | false | report against the step |
| true | true | true | report separately as application migration work and continue |

##### Wider Draft Review

Compare each independently keyed non-logic collection in its own section before and after the step. A new file, a new owner or a changed declaration needs its wider context. For a continuing collection, the structure is the section text outside the items, ignoring surrounding blank lines. Compare the order of the keys surviving in both versions. Identify unchanged items by the replacement comparison in [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands). A change confined to another section cannot justify copying this one.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Same owner?, Same structure?, Same surviving order?, Repeats unchanged items?

| Same owner? | Same structure? | Same surviving order? | Repeats unchanged items? | Result |
|---|---|---|---|---|
| false | - | - | - | context |
| true | false | - | - | context |
| true | true | false | - | context |
| true | true | true | false | report place |
| true | true | true | true | report place and keys |

Context permits the section's complete text. A report names the wider Place and, where the result calls for keys, every unchanged item it contains.

##### Keyed Item Operations

The checker resolves the complete key against one eligible collection as it stands before the step. An ambiguous owner, an incomplete key or overlapping Drafts prevents placement. The match count is the number of existing items with that key. A complete Snippet holds exactly one valid item whose entire key matches the Place. A replacement can be complete and still repeat its source. Redundancy is checked independently of placement under [`§ Design Plan Step § Design Plan Step Draft § Where a Draft Stands`](#where-a-draft-stands).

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

The checker resolves annotations from untouched code and from code Snippets against the resulting collection. A partial code Snippet leaves the rest of its file unspecified. At apply, the builder chooses the final key and placement and checks references in the actual files against the step Objectives.

##### Fixture Citations in a Draft

The draft checks classify each citation before resolving it. A fixture Snippet is the input of a well-formed record as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Test Fixture`](/specs/methodology/skills/authoring-a-skill.md#test-fixture) defines it. A catalog quotation matches when the listed file, as the step leaves it, contains the quoted citation in such a Snippet.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Citation location, Matches the listed fixture? \
**Input Values:**
  - Citation location: "fixture Snippet", "fixture index description", "elsewhere"

| Citation location | Matches the listed fixture? | Resolve against the project? |
|---|---|---|
| "fixture Snippet" | - | false |
| "fixture index description" | true | false |
| "fixture index description" | false | true |
| "elsewhere" | - | true |

#### Semantic Checks

**Records:**
  - **Name:** draft-owed \
    **Tests:** each step carries a Draft of each place [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) has it owe one for. What a Draft holds is [`§ Design Plan Step § Design Plan Step Draft § Semantic Checks [Name: construct-drafted-whole]`](#semantic-checks-1)'s to test \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design plan step

  - **Name:** construct-drafted-whole \
    **Tests:** each text Draft presents its complete reviewable unit as [`§ Design Plan Step § Design Plan Step Draft § When a Draft Earns Its Place`](#when-a-draft-earns-its-place) assigns it, including the owned values of a keyed record, or identifies a removal explicitly at the item's Place. A finding identifies the Place and the missing or extraneous part \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/design-specs/`](/.ai/skills/design-specs) Refactor and refine, then the reviews and the approval
      - [`.ai/skills/implement-specs/`](/.ai/skills/implement-specs) Design, Refactor, Refine, then the reviews

    **Unit:** per design plan step
