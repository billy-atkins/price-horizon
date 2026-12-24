## An Audit Assignment

The audit of the specs is divided by its script, as [`§ An Audit Assignment § An Audit's Run`](#an-audits-run) has the audit run. The code audit is divided by its coordinator.

The code audit's script derives the judgments the audit owes, as [`specs/methodology/working-files/check-evidence.md § Check Evidence`](/specs/methodology/working-files/check-evidence.md#check-evidence) has it. The coordinator gives each judgment to one reader. It assigns responsibility for each comparison that spans two readers' assignments. Each reader follows the applicable method independently.

The coordinator fills each field of the audit assignment template, [`specs/methodology/design-workflow/audit-assignment-form-template.md`](/specs/methodology/design-workflow/audit-assignment-form-template.md), in the template's order.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| Audit and revision | The audit kind, audited revision and report |
| Scope | For a full audit, `code`. For a targeted audit, the change its run reads, from the revision its Base Revision names. For either kind, the reading methods governing its checks too |
| Assignment | The units and judgments the reader owns |
| Shared comparisons | The relationships the reader judges or supplies evidence for |
| Return | The place for results, evidence and outstanding judgments |

### An Audit's Run

An audit of the specs is run in passes. In each pass the audit skill's script packs the judgments into shares, fresh readers answer them, and the script joins what the readers wrote. A judgment is owed an answer as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has one owed.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Algorithm` \
**Inputs:** none \
**Output:** none \
**Runs When:**
  - [`specs/methodology/design-workflow/order-of-a-designs-work.md § The Order of a Design's Work § The Apply`](/specs/methodology/design-workflow/order-of-a-designs-work.md#the-apply)
  - a user starts an audit of the specs outside a design

**Why:** Each pass packs smaller shares than the pass before. A reader stopped short by the size of its share leaves judgments unanswered. A reader of the next pass then meets them with room to answer.

| Step | Action | Terminates |
|---|---|---|
| 1 | Set size factor to 1 | none |
| 2 | Pack each judgment owed an answer into a share, as [`§ An Audit Assignment § A Share`](#a-share) has a share packed, the pass allowing the share size times the size factor | none |
| 3 | Start a fresh reader for each share with the brief of [`§ An Audit Assignment § A Reader's Brief`](#a-readers-brief), and wait for its answers file, written as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers`](/specs/methodology/working-files/check-evidence.md#a-readers-answers) has it. Run no more readers at once than [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) allows | none |
| 4 | Take in each answers file, keeping an answer or leaving its judgment unanswered as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]`](/specs/methodology/working-files/check-evidence.md#script-checks) has it | none |
| 5 | Set size factor to size factor / 2 | none |
| 6 | If judgments owed > 0 and answers added > 0, Go to step 2; otherwise, continue | judgments unanswered |
| 7 | Write the report [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report`](/specs/methodology/working-files/check-evidence.md#an-audits-report) gives. End | none |

**Who runs it.** Starting readers and running the script ask no judgment and no coldness: the script packs, the brief is fixed, and no answer passes through whoever runs the audit. So anyone able to start agents runs an audit, the builder among them. Whoever runs it reads no audited file and no reader's answer, and adds no reading of its own. Every reader is a cold agent ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).

### A Share

A share is what one reader is given: the judgments it answers, and everything it opens to answer them. The script packs the owed judgments into shares:
- Each judgment is in exactly one share. So no two readers answer one judgment, and nothing two readers return is reconciled.
- The judgments of one check over one file go together. More checks over the file join them while their entry cost leaves the share room to read the file.
- A unit's pairs go together while they fit. A unit with more pairs than one share holds has them spread over more shares, the unit in each.
- A unit too large for a share is a share of its own.
- No other share gives its reader more to open than the pass allows, as [`§ An Audit Assignment § An Audit's Run`](#an-audits-run) has it, from the share size [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) works out. A share's size counts everything it gives its reader to open.

For each judgment, a share holds the check with where its method is found, the unit and the exact place read with it. Where a check compares a unit with the text it replaced, that place is the unit's text at the earlier revision. For each file, a share holds the script's candidates.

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

The share size is the most a share gives its reader to open: `(W - E) / (1 + k)` tokens.

### Facts

**Records:**
  - **Name:** judgments owed \
    **Type:** number \
    **Decimal Places:** 0 \
    **Means:** how many judgments on the audit's list are owed an answer once a pass has joined

  - **Name:** answers added \
    **Type:** number \
    **Decimal Places:** 0 \
    **Means:** how many answers the pass kept as it joined

  - **Name:** judgments unanswered \
    **Type:** number \
    **Decimal Places:** 0 \
    **Means:** how many of the judgments the audit's checks could ask over its files hold no kept answer. The count takes in a judgment not yet owed, so a judgment that comes to be owed leaves it unchanged. Each answer kept lowers it

### A Reader's Brief

A brief starts every reader of an audit of the specs, and the reader is given nothing else. The brief's blanks name the reader's share and its answers file, filled from what the script printed. The brief every reader starts with:

```text
You are a cold agent reading one share of a Spec of Record audit of the specs. You are cold: you wrote none of what you read, and you change nothing but your answers file and helper files of your own.

Share: {share file}
Answers: {answers file}

Read specs/AGENTS.md, then specs/methodology/glossary/glossary.md. Your share names judgments. For each it gives the check and where its method is found, the unit and the exact place read with it. For each file it gives the script's candidates. Read a check's method before you judge by it. Read each unit and each place in full, and run no search for more to judge, as specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check has a reader read: the share holds everything you judge. You may search to confirm what a unit says about other text. Judge the files as they stand, and read what they replaced only where the share names it.

Answer every judgment of your share. Write your answers to your answers file as you finish each file of the share, in the form specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers gives. Other readers work beside you, so keep each helper file you write in your answers file's folder, its name opening with your share file's name.

To understand a unit you may open more than your share holds. A breach you meet there is a review observation. A finding answers a judgment of your share.
```