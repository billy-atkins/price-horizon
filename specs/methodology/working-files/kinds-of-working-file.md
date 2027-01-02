## Kinds of Working File

A working file is never committed. No reader of the specs needs one. The project's `.gitignore` ignores each, by a line naming it or a directory holding it, and no line un-ignores one. Which specs may name one is set in [`specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed`](/specs/methodology/sourcing-and-citation/which-references-are-allowed.md#which-references-are-allowed). What a working file settles reaches a reader only through the spec it changes. In construction's terms, a design document is a change order, and the specs are the as-built drawings: the plans kept true to what stands, so the next change starts from the building as it is.

**Reference Key:** File \
**Required:** Holds

| File | Holds |
|---|---|
| `.ai/plans/` | the plans the skills write, a design document among them ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)), the durable working records under `.ai/plans/history/` keyed by skill, design and revision, and independent briefs under `.ai/plans/briefs/` |
| `.ai/follow-ups.md` | optional to-dos, shown and changed at any time through [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) under [`specs/methodology/working-files/follow-up.md § A Follow-up`](/specs/methodology/working-files/follow-up.md#a-follow-up) |
| `.ai/tmp/` | the skills' own output, a design's check reports and an audit run's reports among it, the folder a skill's serving process keeps its files in, and the folder a run of the tests writes within |

A design step never edits a working file. The skill writing a design maintains its document. A working file lies in `working-files`, a scope no design declares ([`specs/methodology/working-files/design-document/scope-a-design-declares.md § The Scope a Design Declares`](/specs/methodology/working-files/design-document/scope-a-design-declares.md#the-scope-a-design-declares)).

**An open question.** A question about what is specified is recorded in a spec, per [`specs/methodology/spec-placement/open-question.md § Open Question`](/specs/methodology/spec-placement/open-question.md#open-question). A working file never holds one.

### When a Working File Takes a Changed Form

Use the owner and the document's state to decide when to adopt a changed form:
- **Frozen?** Whether explicit direction has frozen this design.
- **Whose file.** The owner when the form changes.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Frozen?, Whose file \
**Input Values:**
  - Whose file: "the changing design's own", "a design's begun after the apply", "any other"

| Frozen? | Whose file | Takes the New Form |
|---|---|---|
| true | - | keep the form in which the document was authorized |
| false | "the changing design's own" | as its apply lands the form |
| false | "a design's begun after the apply" | from its start |
| false | "any other" | when the work next takes the file up, by the builder working it and by no one before then |

While a design changing a form is designed and reviewed, its own working files are written and checked by the rules in force. So no round judges its record by a form its steps are still writing. A new form changes how a log entry is written, never what the entry records of its event ([`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry)). Before the commit, the builder runs the new form's checks on the changing design itself, wherever that design's records hold what the checks read. A record written before the form may lack a fact a check reads. Only what that check would conclude from the fact is then left open.

Interpret its entries under the form they had at creation. Record facts from later forms in its continuation.

No design's work reads another design's working files to bring them to its form. Reading them would fill the builder's context with work that is not its own. Until a working file is brought to the form, it stands as it was written. A check asked of it reports what the form in force does not take. A record it holds from before that form is read under the form the record was written with. [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § A Design Written Under the Earlier Rules`](/specs/methodology/working-files/design-document/what-blocks-what.md#a-design-written-under-the-earlier-rules) gives a design written under the earlier dependency rules its reading.

### A Stale Reference

A design's change can leave a reference in a working file stale. The changing design's own document is set aside here, since [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document § What a Design's References Read`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#what-a-designs-references-read) says what becomes of its references. What becomes of any other reference is decided by the questions:
- **Kept as history?** Whether the reference stands in a record kept as it was written, such as a log entry, a steer's record or a report whose entry is appended.
- **The changing design's own file?** Whether the file is one of the changing design's own.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Kept as history?, The changing design's own file?

| Kept as history? | The changing design's own file? | The Reference |
|---|---|---|
| true | - | left as it was written |
| false | true | rewritten by the design's builder as the change is made |
| false | false | rewritten by the builder who next takes the file up |

### A Design's Folder

A design's folder is `.ai/tmp/<skill-name>/<design>/`. Every file a design's work leaves under `.ai/tmp/` sits in the design's folder, under the folder of the skill writing the design. So a reader and a script find a design's files by where they sit. A file no design's work writes, such as an audit run's report with the files of the run beside it, or the render of a diagram drawn outside a design's work, stays where its own skill puts it. The kinds of file a design's folder holds, each where its row has it:

**Reference Key:** Kind \
**Required:** Sits In

| Kind | Sits In |
|---|---|
| report | `reports/<check kind>/`, named `{n}.md` by the kind and the number of the log entry naming it, as `reports/self-review/3.md` for `self-review-3` ([`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report)) |
| frame research | `research/<identifier>.md`, the file identified by the active design under [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area) |
| diagnosis | `diagnosis/`, named `{n}.md`, n counting the diagnoses the design's `design-reassessment` entries name, as `diagnosis/3.md` for the third, whatever the count of the entry naming it ([`specs/methodology/working-files/diagnosis.md § A Diagnosis`](/specs/methodology/working-files/diagnosis.md#a-diagnosis)) |
| search | `searches/<kind>/<n>/`, holding the files the searches of one check write. It is named as the check's report `reports/<kind>/<n>.md` is, as `searches/independent-review/1/` beside `reports/independent-review/1.md`. The builder's own searches sit in `searches/builder/` |
| script | `scripts/` |
| test run | the `tests` subfolder, holding what [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run) has a run write |
| backup | `backups/`: a copy of a file taken before the builder changes it, named for the file it copies and the moment it was taken |
| scratch | `scratch/`: every other file, a script's input or output and the builder's working text among it |

Every agent searching in a design's work writes in a folder of its own, so no two agents write one file. A cold agent works its folder out from the report its brief names. Work belonging to no design keeps the files of its searches with its other files, never in the search's own scratch space. That work decides how long those files stay.

A design's folder lasts as long as the design's work. Verify the durable record under `.ai/plans/history/` before temporary cleanup, as [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What`](/specs/methodology/working-files/design-document/what-blocks-what.md#what-blocks-what) has a finished design archived. So nothing a design hands on ever needs a file under `.ai/tmp/`. A spawned design, and the application work a canon design hands on, each carry what is needed to take them up, or name operative files to read fresh. A follow-up does as [`specs/methodology/working-files/follow-up.md § A Follow-up [Part: Body]`](/specs/methodology/working-files/follow-up.md#a-follow-up) has it. Retain the authorized revision, user decisions, check results, accepted research and issue evidence needed to verify them, and the terminal disposition, for as long as the archived design stands. Never depend on the temporary folder to reopen that account.

A report with no entry yet can turn out to be written in another form than the one [`specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report`](/specs/methodology/working-files/checks-report/parts-of-a-checks-report.md#parts-of-a-checks-report) gives. The builder takes such a report in, and what the user says of it, as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) has feedback taken in. That report is moved to the design's `scratch/`. Its check is run again, and the new report is written in the form. The user says where the design's work is taken up from.

### A Skill's Scratch Space

Each skill keeps its output in `.ai/tmp/<skill-name>/`, a directory of its own, so one skill's output is never mistaken for another's. The skill creates the directory if it is not there. A skill does not delete its output when it finishes. The output is usually the whole point, and something downstream, an agent or a person, is about to read it.

What a skill should clean is its *stale* output, a file left behind from a previous run that no longer corresponds to anything. A reader has no way to tell such a file from a current one. Output that some work still needs is not stale. A superseded report goes together with the assignment and evidence of its run, once no work needs the run. A design's later targeted run of an audit supersedes none of its earlier ones. The design's log names each run's report. The code audit's runs join for the commit, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry § Audit Credit`](/specs/methodology/working-files/design-log-entry.md#audit-credit) has them. Output whose own rule says when it goes, goes only then. An audit's kept answers never go, as [`specs/methodology/working-files/check-evidence.md § Check Evidence § Kept Answer`](/specs/methodology/working-files/check-evidence.md#kept-answer) has it.

### A Skill's Serving Process

A skill whose script runs one process serving the project's callers keeps that process's files in `.ai/tmp/<skill-name>-process/`. The folder holds the files the process is found and reached by: its lock, its address, and what it records of its own state. The folder is apart from the skill's scratch space. So the process holds no file of the scratch space open while it serves nothing, and never blocks the scratch space from being deleted while no work runs.

### Where a Test Run Writes

No test output goes in the design document. The project's turn file sits in `.ai/tmp/tests/` for every run. [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run`](/specs/methodology/skills/authoring-a-skill.md#a-run) sets what a run writes, how a project root's runs take turns, what clears a run's files and what a run leaves. Where a run writes is decided by its answers to the questions:
- **Started by another run?** Whether another run of the tests started it, one made in a design's work or outside one.
- **In a design's work?** Whether it is made in a design's work.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Started by another run?, In a design's work?

| Started by another run? | In a design's work? | Writes In |
|---|---|---|
| true | - | a folder of its own under the run that started it |
| false | true | where the `test run` kind sits in [`§ Kinds of Working File § A Design's Folder`](#a-designs-folder) |
| false | false | `.ai/tmp/tests/` |

### Briefs

A brief here is an independent brief: a free-form collection of thoughts saved under `.ai/plans/briefs/`. It is not the brief a cold agent is started with. Anyone may write one at any time. It can hold a discovery, a question to explore, research, a rough approach or anything else worth remembering. It needs no design, template, required fields, validation or approval. Its contents bind no one.

When a solution sketch could help someone resume, explain what prompted it, what evidence made it promising and which assumption could overturn it. Separate a user requirement from a suggestion. On returning to the idea, test it against what holds now. Keep what the evidence supports even if another approach proves better. A reviewer still works within [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`](/specs/methodology/design-workflow/design-refactor-refine.md#what-a-review-reads). The briefs folder is never a skill's plans folder. A brief stays outside the workstack whatever text it contains.

To follow a reference to a brief, run the shared design script's `--find-brief ./NAME` with the filename from its Spec of Record address. The `./` prefix keeps a leading hyphen part of the name. The script checks `.ai/plans/briefs/` and `.ai/plans/briefs/archive/` together. It returns the sole match. For an active brief it also gives a `Selection`, the value that identifies the file as the lookup read it and that archiving the brief asks for. Take in the result as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback`](/specs/methodology/design-workflow/design-refactor-refine.md#receiving-feedback) directs. Report a missing or ambiguous reference without choosing a file. [`specs/methodology/working-files/design-document/what-blocks-what.md § What Blocks What § Briefs a Design Refers To`](/specs/methodology/working-files/design-document/what-blocks-what.md#briefs-a-design-refers-to) covers the user's archive choice at completion.

### A Skill's Plans

A skill's plans are `.ai/plans/<skill-name>/`. A skill describing a change before making it writes each plan to a file of its own in that directory. So each plan is read, reviewed and handed to a cold agent whole. The skill creates the directory if it is not there. Each skill has a directory of its own, so one skill's plans are never mistaken for another's.
