## A Follow-up

A follow-up is a to-do that may stay open indefinitely. Anyone can ask to check or change the list with or without a design in progress. A design may hand off work to it. Each entry gives a reader enough context to decide whether to take up the work.

The user sees and approves the exact new or amended text before it is written. Deletion says nothing about completion. No backup, archive or other recoverable copy of a deleted entry survives in the working files. A design's log keeps only what identifies the decision and the destination of a handoff. It never copies a follow-up's entry, whether the entry still stands or is deleted.

The first heading of `.ai/follow-ups.md` is `# Follow-ups`. A short introduction names the list and cites this section. The remaining headings group the entries by priority. Each priority heading appears at most once. The priorities, in the order their headings stand:

**Reference Key:** Priority Heading \
**Required:** Means

| Priority Heading | Means |
|---|---|
| `## High` | the work to consider first |
| `## Medium` | work that can wait for High |
| `## Low` | work that can wait for both |

Names are unique across the list. The parts of each entry, each nonempty, in order:

**Reference Key:** Part \
**Required:** Form, Required, Holds

| Part | Form | Required | Default Value | Holds |
|---|---|---|---|---|
| Name | a `###` heading, a kebab-case slug ([`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion)) | true | | the name the follow-up is referred to by |
| Status | a `**Status:**` field | true | | where the follow-up is in this section's life cycle |
| Category | a `**Category:**` field | true | | what kind of gap it is, such as under-developed, stale wording, a missing citation, or an open scope decision |
| Location | a `**Location:**` field | true | | the file, section or files it concerns |
| Body | prose | true | | the work and the context needed to take it up, stated in the follow-up itself or as operative files to read fresh, never as a file under `.ai/tmp/`. Name the source design when it handed on the work |

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| not-started | recorded, and not yet taken up | true | false |
| in-progress | taken up, usually as a design document | false | false |
| done | resolved and removed | false | true |
| deleted | discarded at the user's request and removed | false | true |

**Table Name:** Transitions

| From | To | Trigger |
|---|---|---|
| not-started | in-progress | the work is taken up |
| in-progress | not-started | [`specs/methodology/working-files/design-document/states-a-design-moves-through.md § The States a Design Moves Through [States.State: abandoned]`](/specs/methodology/working-files/design-document/states-a-design-moves-through.md#the-states-a-design-moves-through) of the design document taking it up is entered |
| in-progress | done | the change that resolves it lands |
| in-progress | done | the user decides nothing needs to change |
| not-started | done | a change made for another reason resolves it |
| not-started | done | the user decides nothing needs to change |
| not-started | deleted | the user explicitly requests deletion |
| in-progress | deleted | the user explicitly requests deletion |

Close each Markdown code fence within the entry that opens it. An unclosed fence can hide the next entry, so the script reports the opening line. A repair must insert the approved closing fence before determining entry boundaries for any other correction.

A check leaves the file unchanged. It reports each offending place, the rule the place breaks and what would satisfy the rule. A change succeeds only when the whole result conforms, including any approved corrections. No unrelated entry changes. A refusal, failure or change to the file since approval leaves the current file intact.

### Script Checks

**Records:**
  - **Name:** follow-up-file-valid \
    **Tests:** the whole document conforms to the format in [`§ A Follow-up`](#a-follow-up). \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--check-follow-ups`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--add-follow-up`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--update-follow-up`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--delete-follow-up`

  - **Name:** follow-up-change-valid \
    **Tests:** a proposed write changes only the selected entries and approved repairs according to [`§ A Follow-up`](#a-follow-up). \
    **Reads:**
      - `working-files`

    **Carried Out By:**
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--add-follow-up`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--update-follow-up`
      - [`.ai/skills/manage-follow-ups/`](/.ai/skills/manage-follow-ups) `--delete-follow-up`
