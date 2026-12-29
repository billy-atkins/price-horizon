## An Audit Assignment

The audit of the specs is divided by its script, as [`§ An Audit Assignment § An Audit's Run`](#an-audits-run) has the audit run. The code audit is divided by its coordinator.

The code audit's script derives the judgments the audit owes, as [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) has it. The coordinator gives each judgment to one reader. It assigns responsibility for each comparison that spans two readers' assignments. Each reader follows the applicable method independently.

The coordinator fills each field of the audit assignment template, [`specs/methodology/design-workflow/audit-assignment-form-template.md`](/specs/methodology/design-workflow/audit-assignment-form-template.md), in the template's order.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| Audit And Revision | The audit kind, audited revision and report |
| Scope | For a full code audit, `code`. For a targeted audit, the change its run reads, from the revision its Base Revision names. For either kind, the reading methods governing its checks too |
| Assignment | The units and judgments the reader owns |
| Shared Comparisons | The relationships the reader judges or supplies evidence for |
| Return | The place for results, evidence and outstanding judgments |

### An Audit's Run

An audit of the specs is run in passes. In each pass the audit skill's script packs the judgments into shares, fresh readers answer them, and the script joins what the readers wrote. A judgment is owed an answer as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has one owed.

Each judgment starts with the full share size under [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share). Its size factor starts at 1. It halves for each earlier assignment of that judgment to a reader in this run. Pack judgments with the same factor together. A new follow-up receives the full allowance even in a later pass.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - kept answers

**Output:**
  - kept answers

**Runs When:**
  - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)
  - a user starts an audit of the specs outside a design

**Why:** A smaller share leaves more room to finish a judgment a reader attempted. A comparison that exceeded an empty share never reached a reader. Trying it again with less room would waste preparation time.

| Step | Action | Terminates |
|---|---|---|
| 1 | Set pass number to 1 | none |
| 2 | For each share of packed shares(owed judgments(kept answers), pass number), at once, gathering answers accepted into pass answers: steps 3 to 4 | none |
| 3 | Have a fresh reader read the share, from the brief of [`§ An Audit Assignment § A Reader's Brief`](#a-readers-brief) to its end. It writes its answers file as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers`](/specs/methodology/working-files/check-evidence.md#a-readers-answers) has it | none |
| 4 | Set answers accepted to accepted answers(share) | none |
| 5 | Set answers added to count(flatten(pass answers)) | none |
| 6 | Set kept answers to concatenate(kept answers, flatten(pass answers)) | none |
| 7 | Set judgments owed to count(owed judgments(kept answers)) | none |
| 8 | Set pass number to pass number + 1 | none |
| 9 | If judgments owed > 0 and answers added > 0, Go to step 2; otherwise, continue | judgments unanswered(kept answers) |
| 10 | Write the report [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report`](/specs/methodology/working-files/check-evidence.md#an-audits-report) gives. End | none |

**Readers at once.** The readers of one pass read at the same time, never more of them than [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) allows at once. A share beyond that number has its reader started as an earlier reader ends.

**Who runs it.** Starting readers and running the script take no reasoning about the audited files and no coldness: the script packs, the brief is fixed, and no answer passes through whoever runs the audit. So anyone able to start agents runs an audit, the builder among them. Whoever runs it reads no audited file or reader's answer. The dispatcher contributes no reading of its own. Every reader is a cold agent ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).

### A Share

A share gives one cold reader an audit package and a target assignment. The package tells the reader how to judge. The assignment identifies the judgments and supplies their evidence. Plan the work for each target before combining targets into shares.

#### An Audit Package

Separate the judgments still owed by the evidence they require under [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Semantic Families`](/specs/methodology/semantic-check-methods/reading-units.md#semantic-families). Within each evidence group, collect all the checks and comparisons for each target. Use the target named by the judgment even when a companion is longer or appears beside many targets.

A target's checks can share a reader only within one semantic family. An unrelated question can influence how a reader interprets the target. Give the reader as many compatible checks on that target as the share can hold. Where a method still owes a reading outside the classification, keep that reading separate and complete under [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Classification of Reading Checks`](/specs/methodology/semantic-check-methods/reading-units.md#classification-of-reading-checks).

Give each reader only the instructions common to every audit, the rules for the assigned checks and the material those checks require the reader to judge or compare. Keep planning details and unrelated checks out of the reading.

A bundle consists of the checks assigned to a reader. Give each check's stable ID, question, applicable method passages, governing rules, exceptions, prerequisites, evidence requirements and reporting instructions once. A family sets the boundary of compatible work. When a share splits, derive each new package from the judgments in that share.

Readers assigned the same bundle receive the same package, word for word and in the same order. Present it as the common opening of each share. Put reader-specific paths, judgment names, targets and evidence in the assignment that follows. A system that caches matching prefixes can then reuse the common input. Count the full package against each reader's working limit even when the system reuses it.

#### Dividing the Targets

Preserve every judgment and its evidence. Within each evidence group, use the fewest readers that can complete the compatible work on each target under [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share). Count the package, assignment lines, evidence and work of reasoning and answering. Apply the size factor of [`§ An Audit Assignment § An Audit's Run`](#an-audits-run). If a target's compatible work fits an empty share, keep it together even when the current share has room for only part of it.

Compare plans within one evidence group and family. Try whole targets together by common bundle and by common companion. Also try keeping different bundles apart. Size each proposed share with the questions, rules and evidence it will actually deliver. Count shared evidence and text already supplied as a rule once per share. Prefer complete coverage, then fewer readers per target, then less total reading. Break ties by preferring reusable package openings and then a smaller largest share. Equal question counts alone give no measure of reading work.

Each assignment identifies the judgments owed for each target. A check in the package applies only where the assignment calls for it. The same target may need several packages. The evidence group names the material that accompanies every target. Supply the parts of the unit needed to judge it.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Evidence group \
**Input Values:**
  - Evidence group: "Target only", "Target plus known other", "Target plus search matches"

| Evidence group | Companions |
|---|---|
| "Target only" | none |
| "Target plus known other" | each identified companion, including the earlier version for a change comparison |
| "Target plus search matches" | every assigned candidate with its link to the passage that led to it |

[`§ An Audit Assignment § A Share § Reuse of a Pair Search`](#reuse-of-a-pair-search) decides which searches the script can reuse. A recovered pair needs the same judgment as a newly discovered pair.

When the compatible work for one target exceeds an empty share, divide that work among readers. Keep each comparison with the evidence it requires. Identify shared text for every judgment that uses it. Preserve dependencies outside the share.

**Complete context.** Give each reader the entire comparison required by the assigned check. A file reference identifies the source. The attributed claim determines what the auditor needs from it under [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units § Script References`](/specs/methodology/semantic-check-methods/reading-units.md#script-references). Split work between judgments. Never shorten a judgment to make it fit.

With two revisions, show identical lines once when that saves space. Give their addresses in both revisions and identify additions, replacements and removals. Bind the answer to both original readings.

For tests reading a fixture, the script may show identical source lines once in full and use a short local key at every repeated occurrence. Distinguish keys from source text. Preserve each occurrence's file and physical line number. Count the key, its full text and every use against the allowance.

For an architecture comparison, retain the entire overview and detail file. Within each file the reader may use a key that gives a repeated reference once in full. Keep its heading or file name at each use with an unambiguous reference to the exact wording and destination. Count the key against the allowance.

If one judgment with its own package and evidence exceeds the limit, leave it unanswered. Record the entry cost, current and earlier text, companion evidence, working limit, work allowance, size factor and excess. Skip further attempts on the same evidence, package and allowance. Report distinct oversized judgments, failed packing attempts and judgments still blocked by size separately.

Give each judgment that fits to one reader in the pass. For judgments that can share an answer under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § A Shared Answer`](/specs/methodology/working-files/check-evidence.md#a-shared-answer), give one reader the common text once, with the group name and each location's name. When a check requires another reader's decision, wait for that result before assigning the dependent work. Its first assignment has the ordinary working allowance. Join answers against the judgments owed, accounting for each judgment once. Only judgments still owed can enter a later pass.

#### Reuse of a Pair Search

The script decides whether to reuse a search for pairs of rule passages from these facts:
- **Complete?** Did the search finish, even if it found no pair?
- **Same target?** Does the search cover the same snapshot?
- **Same scope?** Does it cover the same selection of files?
- **Same rules?** Are the rules for discovering pairs unchanged?

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Complete?, Same target?, Same scope?, Same rules? \
**Default Output:** repeat the search \
**Why:** Only a complete search with identical inputs establishes which pairs a reader must examine.

| Complete? | Same target? | Same scope? | Same rules? | Search |
|---|---|---|---|---|
| true | true | true | true | reuse the result |

### The Limits of a Share

The size of a share follows from the figures a share is limited by. A figure no run has measured is a guess, and its Basis says so. The script takes each figure from its row.

**Reference Key:** Name \
**Required:** Figure, Value, Basis, Why

| Name | Figure | Value | Basis | Why |
|---|---|---|---|---|
| `W` | Working limit | 300,000 tokens | set by the user | a reader judges well only while everything it reads and checks stays within what it can hold. Many agents' hard limit is higher, and a limit below it keeps the split from leaning on any one agent's |
| `E` | Entry cost | counted for each share | counted by the script | count [`specs/AGENTS.md`](/specs/AGENTS.md), the glossary, the package delivered in the brief and the assignment's own lines. Count each shared passage once within the share. A larger entry leaves less room for targets and evidence |
| `k` | Work per token read | 1.5 | a guess | a reader spends tokens reasoning and writing for each token it reads, and a share that left no room for them would stop its reader short |
| `N` | Readers at once | 4 | a guess | too many agents at once has stopped work on a user's machine |

[`§ An Audit Assignment § Facts [Name: share size]`](#facts) works the share size out from these figures.

### Facts

**Records:**
  - **Name:** kept answers \
    **Type:** list<string> \
    **Means:** the fingerprint of each judgment holding a good kept answer ([`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer))

  - **Name:** owed judgments \
    **Type:** function<list<string>> -> list<string> \
    **Means:** given the kept answers, the judgments on the audit's list owed an answer. The audit skill's script works it out

  - **Name:** pass number \
    **Type:** number \
    **Decimal Places:** 0 \
    **Means:** the position of the pass in this run, starting at 1

  - **Name:** packed shares \
    **Type:** function<list<string>, number> -> list<string> \
    **Means:** given the judgments owed and the pass number, the shares the script packs under [`§ An Audit Assignment § A Share`](#a-share). The script uses each judgment's assignments in earlier passes to determine its size factor

  - **Name:** accepted answers \
    **Type:** function<string> -> list<string> \
    **Means:** given a share, the fingerprint of each judgment its answers file answers, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]`](/specs/methodology/working-files/check-evidence.md#script-checks) has an answer kept. The audit skill's script works it out

  - **Name:** share size \
    **Type:** function<number, number, number> -> number \
    **Unit:** tokens \
    **Derivation:** function(W, E, k) (W - E) / (1 + k) \
    **Means:** the most a first assignment gives its reader to open, given the figures of [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) by their names

  - **Name:** judgments owed \
    **Type:** number \
    **Decimal Places:** 0 \
    **Means:** how many judgments on the audit's list are owed an answer once a pass has joined

  - **Name:** answers added \
    **Type:** number \
    **Decimal Places:** 0 \
    **Means:** how many answers the pass kept, however many times the script joined its answers files

  - **Name:** judgments unanswered \
    **Type:** function<list<string>> -> number \
    **Decimal Places:** 0 \
    **Means:** given the kept answers, how many of the judgments the audit's checks could ask over its files hold none. The count takes in a judgment not yet owed, so a judgment that comes to be owed leaves it unchanged. Each answer kept lowers it. The audit skill's script works it out

### A Reader's Brief

A brief starts every reader of an audit of the specs. Give the reader nothing else. The fixed instructions form the common part of [`§ An Audit Assignment § A Share § An Audit Package`](#an-audit-package). Fill the assignment with the share and answers paths the script printed. The opening pieces supply the bundle's instructions and rules. Let the reader retrieve them once. Copying them into the brief would repeat the largest part of the opening.

Give each reader the complete brief. Each reader loads the package independently.

```text
You are a cold agent auditing one share. You wrote none of this material. Judge only the assigned J numbers under their exact check labels, including bracketed parts.

Read specs/AGENTS.md and specs/methodology/glossary/glossary.md, then open your share. Read the assigned rules and evidence once in order with the --show-share command in Target assignment. Read one piece per display through the stated count. Recover clipped lines. If possible replace --piece 1 with --piece-stream, send one number per line for this share and close input when done.

Use shared ranges for each J they serve. Read prior text only where assigned. For large test fixtures or script changes follow specs/methodology/semantic-check-methods/reading-units.md § Reading Units. Open other material only to resolve an assigned question. Cite additional evidence in a support line. Leave unsupported judgments open with a reason.

After each file append answers under specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers. Record incidental breaches as observations without pursuing them. Stop once every J and candidate has its required response.

In the share folder open only your assignment, answers and your own helpers prefixed with the share filename. Write only those answers and helpers. Use the audit script only through --show-share.

Target assignment
Share: {share file}
Answers: {answers file}
python -B .ai/skills/audit-specs/scripts/audit-specs.py --show-share {share file} --piece 1
```
