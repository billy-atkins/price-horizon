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

A pass allows a share the share size times the pass's size factor. [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) has the share size worked out.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:**
  - kept answers

**Output:**
  - kept answers

**Runs When:**
  - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)
  - a user starts an audit of the specs outside a design

**Why:** Each pass packs smaller shares than the pass before. A reader stopped short by the size of its share leaves judgments unanswered. A reader of the next pass then meets them with room to answer.

| Step | Action | Terminates |
|---|---|---|
| 1 | Set size factor to 1 | none |
| 2 | For each share of packed shares(owed judgments(kept answers), size factor), at once, gathering answers accepted into pass answers: steps 3 to 4 | none |
| 3 | Have a fresh reader read the share, from the brief of [`§ An Audit Assignment § A Reader's Brief`](#a-readers-brief) to its end. It writes its answers file as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers`](/specs/methodology/working-files/check-evidence.md#a-readers-answers) has it | none |
| 4 | Set answers accepted to accepted answers(share) | none |
| 5 | Set answers added to count(flatten(pass answers)) | none |
| 6 | Set kept answers to concatenate(kept answers, flatten(pass answers)) | none |
| 7 | Set judgments owed to count(owed judgments(kept answers)) | none |
| 8 | Set size factor to size factor / 2 | none |
| 9 | If judgments owed > 0 and answers added > 0, Go to step 2; otherwise, continue | judgments unanswered(kept answers) |
| 10 | Write the report [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report`](/specs/methodology/working-files/check-evidence.md#an-audits-report) gives. End | none |

**Readers at once.** The readers of one pass read at the same time, never more of them than [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) allows at once. A share beyond that number has its reader started as an earlier reader ends.

**Who runs it.** Starting readers and running the script take no reasoning about the audited files and no coldness: the script packs, the brief is fixed, and no answer passes through whoever runs the audit. So anyone able to start agents runs an audit, the builder among them. Whoever runs it reads no audited file and no reader's answer, and adds no reading of its own. Every reader is a cold agent ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).

### A Share

The script packs judgments into shares after finding the pairs to compare. [`§ An Audit Assignment § A Share § Reuse of a Pair Search`](#reuse-of-a-pair-search) determines which searches it can reuse. A recovered pair needs the same judgment as a newly discovered pair.

A share gives one reader its judgments and the material it opens to answer them. The script packs the owed judgments into shares:
- Each judgment that fits goes to one reader in the pass. For judgments that can share an answer under [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer § A Shared Answer`](/specs/methodology/working-files/check-evidence.md#a-shared-answer), give that reader the common text once. Include the group name and each location's name so the reader can distinguish locations without another assignment. Only judgments still owed can enter a later pass under [`§ An Audit Assignment § An Audit's Run`](#an-audits-run).
- The judgments of one check over one file go together where one share holds them all. More checks over the file join them while the share keeps room to read the file. Each check costs the share its entry cost, the figure `E` of [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share).
- A unit's pairs go together while they fit. A unit with more pairs than one share holds has them spread over more shares, the unit in each.
- If a judgment and its required evidence exceed the limit even on their own, leave the judgment unanswered and report why.
- No share gives its reader more to open than the pass allows, as [`§ An Audit Assignment § An Audit's Run`](#an-audits-run) has it. A share's size counts everything it gives its reader to open.

For each judgment, a share holds the check with where its method is found, the unit, the exact place read with it and each other place its answer is for. Where a check compares a unit with the text it replaced, that place is the unit's text at the earlier revision. A share includes every candidate for the checks and lines it assigns. A candidate can depend on material outside the share. Selecting fewer files to read must preserve those dependencies.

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
| `W` | Working limit | 200,000 tokens | set by the user | a reader judges well only while everything it reads and checks stays within what it can hold. Many agents' hard limit is higher, and a limit below it keeps the split from leaning on any one agent's |
| `E` | Entry cost | counted for each share | counted by the script | a reader loads its entry before its reading, and what it loads differs from share to share: [`specs/AGENTS.md`](/specs/AGENTS.md), the glossary, its brief, its share's own lines, the method of each check in the share and each section that check's row cites in Enforces. So a share of many checks is given less to read |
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

  - **Name:** packed shares \
    **Type:** function<list<string>, number> -> list<string> \
    **Means:** given the judgments owed and the size factor, the shares they are packed into, as [`§ An Audit Assignment § A Share`](#a-share) has a share packed. The audit skill's script works it out

  - **Name:** accepted answers \
    **Type:** function<string> -> list<string> \
    **Means:** given a share, the fingerprint of each judgment its answers file answers, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]`](/specs/methodology/working-files/check-evidence.md#script-checks) has an answer kept. The audit skill's script works it out

  - **Name:** share size \
    **Type:** function<number, number, number> -> number \
    **Unit:** tokens \
    **Derivation:** function(W, E, k) (W - E) / (1 + k) \
    **Means:** the most a share of the first pass gives its reader to open, given the figures of [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) by their names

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

A brief starts every reader of an audit of the specs, and the reader is given nothing else. The brief's blanks name the reader's share and its answers file, filled from what the script printed. The brief every reader starts with:

```text
You are a cold agent reading one share of a Spec of Record audit of the specs. You are cold: you wrote none of what you read, and you change nothing but your answers file and helper files of your own.

Share: {share file}
Answers: {answers file}

Read specs/AGENTS.md, then specs/methodology/glossary/glossary.md, then your share file. Keep these readings available. Request consecutive readings together when they fit the display in full.

Then print what the share has you read:

python -B .ai/skills/audit-specs/scripts/audit-specs.py --show-share {share file} --piece 1

The first line gives the piece count. Read each piece once in order. Request consecutive pieces together when the display can show them in full. If it cuts off a piece, resume at the missing lines. Follow specs/methodology/semantic-check-methods/reading-units.md § Reading Units for a fixture with many tests or a change to a script.

Read a check's method before you judge by it. Run no search for more to judge, as specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check has a reader read: the share holds everything you judge. You may search to confirm what a unit says about other text. Judge the files as they stand. Read what they replaced only where the share names it.

A table of judgments names the unit in its file and the check above each judgment. A shared line range supplies evidence for each judgment named beside it. Answer each judgment as you finish its file under specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers. Leave a judgment open when you lack evidence.

Other readers work beside you. In the folder of your share, open only your share, your answers file and helper files of your own. Keep each helper file there, its name opening with your share file's name. Run no other action of the audit's script and none of its code. The answers this project keeps are written by that code, and a reader's run could spoil them.

To understand a unit you may open more than your share holds. A breach you meet there is a review observation. A finding answers a judgment of your share.
```
