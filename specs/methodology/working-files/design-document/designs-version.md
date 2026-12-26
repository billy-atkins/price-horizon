## The Design's Version

A design's version says which state of the design an entry or a report stands at. So an agent or a script finds the reports of the design's current major version from the header and the entries alone. The canon adopts Semantic Versioning for it ([`specs/methodology/external-references.md § External References [Name: Semantic Versioning]`](/specs/methodology/external-references.md#external-references)). The version is written in the standard's form, so the rules on which reports bind read in the standard's terms. Each counter means what the standard says, save where a row of this section's mapping departs from it.

A design's goals stand for its public interface. The frame, stated after the research the goals direct, is the design's working out of its interface rather than a part of it. A design with only its problem is in initial development, at 0.1.0, as the standard starts one. The user's agreement to the goals takes it to 1.0.0, as [`§ The Design's Version [Semantic Versioning Elements.Semantic Versioning: 1.0.0]`](#the-designs-version) maps the standard's 1.0.0 onto that agreement. A design a split spawns starts at 0.1.0. Each major version's rebuilt goals are agreed as the first goals were. No check's report stands before the agreement of its major version's goals.

After 1.0.0, each counter counts its own kind of change:
- **Major.** The design made afresh. Each report remains evidence of the version it read. The rebuilt design identifies the research it carries forward under [`specs/methodology/working-files/design-document/assessed-area.md § Assessed Area`](/specs/methodology/working-files/design-document/assessed-area.md#assessed-area). Its reviews begin with the new major version.
- **Minor.** The goals or the frame changed by the user's steers. [`§ The Design's Version [Semantic Versioning Elements.Semantic Versioning: MINOR]`](#the-designs-version) says how a change to the goals departs from the standard's minor. A change to the frame raises it as the standard lets a substantial change within the private code raise one.
- **Revision.** The steps changed, the goals and the frame standing. It is the standard's PATCH, as [`§ The Design's Version [Semantic Versioning Elements.Semantic Versioning: PATCH]`](#the-designs-version) names it.

Comparing two versions' majors is the standard's precedence.

The design script alone works the version out from the log, by the entries raising it in the order they stand. A raised counter clears each counter after it. The script writes the version to the header, leaving it out at 0.1.0, its default. It refuses a header version the log does not give. Each entry is stamped at the version of the design its work read, as [`specs/methodology/working-files/design-log-entry.md § Design Log Entry`](/specs/methodology/working-files/design-log-entry.md#design-log-entry) has it stamped. Which counter an entry raises is decided by its answers to the questions:
- **Entry.** The entry's kind.
- **Starts a major version?** Whether the entry is a `design-reassessment` entry for a changed foundation, a change of agreement or a historical rebuild without recorded reach, or an old `reassessment` entry whose Decision is other than `go on`. Each records a design reassessment, which starts a major version as [`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § The Runs`](/specs/methodology/design-workflow/design-refactor-refine.md#the-runs) has one start a major version.
- **In initial development?** Whether the version's major is 0.
- **Changes the goals or the frame?** A `steer` entry names the Steering Decisions of its set, and each lists the parts it changes ([`specs/methodology/working-files/steering-decision.md § Steering Decision`](/specs/methodology/working-files/steering-decision.md#steering-decision)). The answer is true where one of those parts is the goals or a part of the frame.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Entry, Starts a major version?, In initial development?, Changes the goals or the frame? \
**Annotations:** Why

| Entry | Starts a major version? | In initial development? | Changes the goals or the frame? | Raises | Why |
|---|---|---|---|---|---|
| "design-reassessment", "reassessment" | true | false | - | major | |
| "design-reassessment", "reassessment" | true | true | - | nothing | a design with no report has nothing to make afresh |
| "design-reassessment", "reassessment" | false | - | - | nothing | the agreement and foundation still stand. A later revision of the steps counts separately |
| "goals-agreed" | - | true | - | major | |
| "goals-agreed" | - | false | - | nothing | the design reassessment before it already raised the major version whose goals the user has now agreed to |
| "steer" | - | - | true | minor | a set of steers raises it once, since its one `steer` entry names each of its Steering Decisions |
| "steer" | - | - | false | nothing | a set changing the steps alone raises nothing of itself, since the `plan-change` its revision brings raises the revision counter, and a set changing nothing raises nothing |
| "plan-change" | - | - | - | revision | |
| not("design-reassessment", "reassessment", "goals-agreed", "steer", "plan-change") | - | - | - | nothing | no other entry changes what the version counts: the step back, the user's approval given there and every check among them |

A row gives each departure from the standard, as [`specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard`](/specs/methodology/sourcing-and-citation/external-reference.md#a-mapping-onto-a-standard) has a departure stated:

**Table Name:** Semantic Versioning Elements \
**Reference Key:** Semantic Versioning \
**Required:** Section, Treatment

| Semantic Versioning | Section | Treatment | Departs For | Why |
|---|---|---|---|---|
| PATCH | 2, 6 | differs: the third counter, named revision, raised by a revision of the steps | the canon's form | every change is a revision, never a patch, as [`specs/AGENTS.md § Constitutional Principles § Revise, Never Patch`](/specs/AGENTS.md#revise-never-patch) has it, so the counter takes the principle's name |
| version increment | 6, 7, 8 | differs: worked out from the design's log by the design script, never set by hand | the canon's form | the log records each event that raises a counter, so a version set by hand could say what the record does not |
| normal version | 2 | differs: 0.1.0 left out of the header and an entry, as a field's default value is | the canon's form | a field at its default is left out, as [`specs/methodology/modeling-constructs.md § Fields`](/specs/methodology/modeling-constructs.md#fields) has a default left |
| 1.0.0 | 5 | differs: marks the user's agreement to the design's goals, never a release | the standard's gap | a design publishes no interface. Its goals stand for one, and the user's agreement defines them, so that agreement marks the version |
| MAJOR | 8 | differs: identifies a rebuild even when goals remain compatible | the standard's gap | a change of foundation can require a fresh design without changing the goals |
| MINOR | 7 | differs: raised once by a set of steers changing the goals or the frame | the standard's gap | a steer can remove a goal while earlier reports remain binding. The builder weighs each finding against the goals in force when settling it |
| pre-release version | 9 | not written | no need yet | a design's state is its Status, and its log records each event, so no spec needs a pre-release part |
| build metadata | 10 | not written | no need yet | no spec needs to tell apart two builds of one version of a design |
