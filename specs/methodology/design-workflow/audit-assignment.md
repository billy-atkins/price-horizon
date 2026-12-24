## An Audit Assignment

The audit of the specs is divided by its script, as [`§ An Audit Assignment § An Audit's Run`](#an-audits-run) has the audit run. The code audit is divided by its coordinator, with the form this section gives.

When the code audit's coordinator divides the reading, each reader receives the same assignment form. The coordinator allocates every judgment once and assigns responsibility for comparisons across assignments. The reader follows the applicable method independently.

The coordinator fills each field of the audit assignment template, [`specs/methodology/design-workflow/audit-assignment-form-template.md`](/specs/methodology/design-workflow/audit-assignment-form-template.md), in the template's order.

**Reference Key:** Field \
**Required:** Description

| Field | Description |
|---|---|
| Audit and revision | The audit kind, audited revision and report |
| Scope | `code` for a full audit, and for a targeted audit the change its run reads, from the revision its Base Revision names. Either way, the reading methods governing its checks |
| Assignment | The units and judgments the reader owns |
| Shared comparisons | The relationships the reader judges or supplies evidence for |
| Return | The place for results, evidence and outstanding judgments |

### An Audit's Run

An audit of the specs is run in passes. Each pass packs, reads and joins:
- **Pack.** The audit skill's script takes the judgments on the audit's list owed an answer, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § How an Audit's Checks Read`](/specs/methodology/design-workflow/design-refactor-refine.md#how-an-audits-checks-read) has a judgment owed. It packs them into shares, as [`§ An Audit Assignment § A Share`](#a-share) has a share packed.
- **Read.** A fresh reader is started for each share with the brief [`§ An Audit Assignment § A Reader's Brief`](#a-readers-brief) holds. No more readers run at once than [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) allows. Each reader writes its answers file as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers`](/specs/methodology/working-files/check-evidence.md#a-readers-answers) has it written.
- **Join.** The script takes in each reader's answers file. It keeps an answer, or leaves its judgment unanswered, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]`](/specs/methodology/working-files/check-evidence.md#script-checks) has an answer kept.

The passes go on until no judgment on the list is owed an answer, or a pass adds no answer. A judgment a pass leaves unanswered is packed in the next pass into a share half the size of the one it was last packed in, so a reader stopped short by the size of its share meets the judgment again with room to answer it. As the run ends, the script writes the report [`specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § An Audit's Report`](/specs/methodology/working-files/check-evidence.md#an-audits-report) gives.

**Who runs it.** Starting readers and running the script ask no judgment and no coldness: the script packs, the brief is fixed, and no answer passes through whoever runs the audit. So anyone able to start agents runs an audit, the builder among them. Whoever runs it reads no audited file and no reader's answer, and adds no reading of its own. Every reader is a cold agent ([`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md)).

### A Share

A share is what one reader is given: the judgments it answers, and everything it opens to answer them. The script packs the owed judgments into shares:
- Each judgment is in exactly one share. So no two readers answer one judgment, and nothing two readers return is reconciled.
- The judgments of one check over one file go together. More checks over the file join them while their entry cost leaves the share room to read the file.
- A unit's pairs go together while they fit. A unit with more pairs than one share holds has them spread over more shares, the unit in each.
- A unit too large for a share is a share of its own.
- No other share gives its reader more to open than the share size [`§ An Audit Assignment § The Limits of a Share`](#the-limits-of-a-share) works out. A share's size counts everything it gives its reader to open.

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

### A Reader's Brief

Every reader of an audit of the specs starts with this brief and nothing else. Its blanks name the reader's share and its answers file, filled from what the script printed.

```text
You are a cold agent reading one share of a Spec of Record audit of the specs. You are cold: you wrote none of what you read, and you change nothing but your answers file.

Share: {share file}
Answers: {answers file}

Read specs/AGENTS.md, then specs/methodology/glossary/glossary.md. Your share names judgments. For each it gives the check and where its method is found, the unit and the exact place read with it. For each file it gives the script's candidates. Read a check's method before you judge by it. Read each unit and each place in full, and run no search for more to judge, as specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check has a reader read: the share holds everything you judge. You may search to confirm what a unit says about other text. Judge the files as they stand, and read what they replaced only where the share names it.

Answer every judgment of your share. Write your answers to your answers file as you finish each file of the share, in the form specs/methodology/working-files/check-evidence.md § Check Evidence § Audit Hand-Back § A Reader's Answers gives.

To understand a unit you may open more than your share holds. A breach you meet there is a review observation. A finding answers a judgment of your share.
```