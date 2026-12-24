## A Report's Stamp

A report is validated by the design script's `--stamp-settled-report`, once the builder has settled it. The action makes every check `--check-settled-report` makes of the report, and then what only validating does:
- Where the report's entry is one at which the research binding the design is read together, the action reads that research ([`specs/methodology/working-files/checks-report/what-the-design-script-checks.md § What the Design Script Checks`](/specs/methodology/working-files/checks-report/what-the-design-script-checks.md#what-the-design-script-checks)).
- For a self-review over applied work, it runs the tests and the checks made with their run, as [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § When Script Tests Run`](/specs/methodology/skills/authoring-a-skill.md#when-script-tests-run) has them run. It writes what they gave into the report's Script Output, with the unit digests [`§ A Report's Stamp § The Digest a Unit Takes`](#the-digest-a-unit-takes) gives.
- It holds the report's evidence to its units, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: applied-evidence-holds-its-units]`](/specs/methodology/working-files/check-evidence.md#script-checks) has it.

Where nothing is reported, the action writes the report's stamp into the Validated field of its Settlement, in the form [`specs/methodology/working-files/stamp.md § A Stamp`](/specs/methodology/working-files/stamp.md#a-stamp) gives. The design script alone writes the stamp. Taking a report up and stamping it leave each part a cold agent wrote as it was handed back. Where anything is reported, the action writes no stamp and clears a stamp the report held.

`--check-settled-report` writes nothing and runs no test. So the builder may check its settling as often as it likes before it validates.

### What the Stamp Covers

The stamp covers the report's text with its own field left out. It covers too the paths and the contents of any further files, as [`specs/methodology/working-files/stamp.md § A Stamp`](/specs/methodology/working-files/stamp.md#a-stamp) has a stamp cover them. A change to the report, to the selection of files or to their contents requires validation again before the entry is appended.

Which further files the stamp covers is decided by the report's answers to the questions:
- **Review round?** Whether the report is a review round's.
- **Self-review?** Whether the report is a self-review's.
- **Over applied work?** Whether it lies over applied work.
- **Read the steps?** Whether the self-review read the design's steps, and not its proposal alone. The answer is false for a self-review whose entry was written before the plan digest was kept.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Review round?, Self-review?, Over applied work?, Read the steps?

| Review round? | Self-review? | Over applied work? | Read the steps? | Further files covered |
|---|---|---|---|---|
| true | - | - | - | the reports of the judgments settled with the round, as [`specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md § A Judgment Settled with a Round`](/specs/methodology/working-files/checks-report/judgment-settled-with-a-round.md#a-judgment-settled-with-a-round) selects them |
| false | true | true | - | the durable files in the design's changes, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing`](/specs/methodology/working-files/design-document/applying-and-committing.md#applying-and-committing) has them |
| false | true | false | true | no file, but the plan digest, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Readiness for Review`](/specs/methodology/working-files/design-log-entry.md#readiness-for-review) has it taken and checked |
| false | true | false | false | none |
| false | false | - | - | none |

### The Digest a Unit Takes

For a self-review over applied work, the action writes into the Script Output the digest of each unit of each file the stamp takes in, before it takes the stamp. A later check then names each unit changed since it was read. A unit is as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § The Scope a Check Runs Over § A Unit`](/specs/methodology/design-workflow/design-refactor-refine.md#a-unit) has one. A digest is the first sixteen hexadecimal digits of the SHA-256 of the unit's text in UTF-8.

Each digest is the one the unit had as the reading read it. Which that is, is decided by the unit's answers to the questions:
- **Owed by the reading?** Whether the reading's assignment holds the unit.
- **Changed while the reading ran?** Whether the unit's text changed between the reading's start and the stamp.
- **The apply's first self-review?** Whether the reading is the apply's first self-review.
- **New since then?** Whether the unit is new since the last stamp or, for the apply's first self-review, since the last commit.
- **Under version control?** Whether the project has a last commit to go back to.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Owed by the reading?, Changed while the reading ran?, The apply's first self-review?, New since then?, Under version control? \
**Annotations:** Why

| Owed by the reading? | Changed while the reading ran? | The apply's first self-review? | New since then? | Under version control? | The unit's digest | Why |
|---|---|---|---|---|---|---|
| true | - | - | - | - | the digest the reading's assignment holds | a fix made in settling the reading is then named as a change |
| false | false | - | - | - | the digest of the unit as it stands | |
| false | true | false | false | - | the digest it had at the last stamp | |
| false | true | false | true | - | none | |
| false | true | true | - | false | the digest of the unit as it stands | there is no commit to go back to |
| false | true | true | false | true | the digest it had at the last commit | |
| false | true | true | true | true | none | |
