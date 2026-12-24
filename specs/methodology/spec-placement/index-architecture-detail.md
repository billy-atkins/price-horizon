## Index, Architecture, Detail

Every directory under [`specs/`](/specs) organizes its files by altitude. New content belongs at the altitude that matches what it is.

**Reference Key:** Altitude \
**Required:** File, Holds

| Altitude | File | Holds |
|---|---|---|
| Navigation | `index.md` | a title and a table naming each file and subdirectory with its description, no content of its own |
| Overview | `architecture.md` | a description of the directory's shape, every directory beneath it included, and of what [`§ What an Overview Describes`](#what-an-overview-describes) names beyond it, in its own words, naming every major piece and how they relate. It is held only where that shape is worth describing as a whole, which not every directory's is. |
| Detail | everything else | one file per file unit ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)), holding the mechanism, schema, or experience, at whatever depth the subject needs |

**The test for new content.** Does it connect pieces, how they relate, why they are arranged as they are, what they add up to? That is overview. Does it specify what one piece does, shows or promises? That is detail, however much it says about the pieces around it.

**An overview read alone.** An `architecture.md` is written so it can be read, understood, and shared in isolation. An architecture document stands apart from the system it describes in the same way, rather than being a portal into it. A closing mention of where fuller detail lives is fine. The overview does not get its meaning from that mention.

**An overview and its detail.** An overview holds no detail of its own. It is the view of the whole from altitude. Zooming in reaches the detail files. By this section's test for new content, a detail has its home in one of those files, and an overview stating the detail restates it from there. What the overview states as its own is what only that height shows: how the pieces connect. A reader of any one file sees the trees and misses the forest.

An overview fails in opposite ways. One that accumulates full detail has stopped being an overview. Move its step-by-step or field-level detail into a file of its own ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)). Repath every citation that pointed at the old location in the same pass. One that thins into a table of citations cannot be understood without opening the files it points at. Write back into it what each piece is and how the pieces relate.

A directory's own mapping table, where it has one, is the one exception. Such a traceability table may be heavy with citations. It stands beside an overview and never replaces one.

**Where a diagram goes.** At every altitude, [`specs/methodology/diagrams.md § Diagrams`](/specs/methodology/diagrams.md#diagrams) decides where a diagram goes.

## What an Overview Describes

An overview describes its directory and every directory beneath it ([`§ Index, Architecture, Detail`](#index-architecture-detail)). It is kept in sync with all it describes ([`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#materialized-views)). What an overview describes beyond its directory:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Directory \
**Default Output:** nothing beyond its directory

| Directory | Describes beyond it |
|---|---|
| [`specs/methodology/`](/specs/methodology) | the skills registered as Spec of Record's, the code their scripts share and the tests of those scripts ([`specs/methodology/skills/registered-skills.md § Registered Skills`](/specs/methodology/skills/registered-skills.md#registered-skills), [`specs/methodology/skills/authoring-a-skill.md § Authoring a Skill`](/specs/methodology/skills/authoring-a-skill.md#authoring-a-skill)) |
| [`specs/application/technical/`](/specs/application/technical) | the code carrying out the application specs, within the code roots its technical stack names ([`specs/methodology/spec-placement/technical-stack.md § The Technical Stack`](/specs/methodology/spec-placement/technical-stack.md#the-technical-stack), [`specs/methodology/code.md`](/specs/methodology/code.md)) |
