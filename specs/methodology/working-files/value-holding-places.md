## A Value Holding Places

A field of a working file may hold places. A field holding several writes them as a list, one place to an item. A field holding one place writes that place alone. Each place is a Spec of Record address, as [`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#writing-a-reference) writes one. It locates a file, a directory, a section within a file, or a part a keyed instance holds.

One place covers another where it is that place or holds it:
- a file covers each of its sections, and each keyed part in it;
- a section covers each section beneath it, and each keyed part in it or in them;
- a part a keyed instance holds covers itself alone;
- a directory covers itself alone, so a place in a file beneath it names the file. Naming a directory never says that a file beneath it was read or judged.

Two Spec of Record addresses name one place only where each part of them is the same: the path, the section and the keyed part.

### Whether a Place Resolves

A place resolves where what it names exists in a version of the files its check could read:
- the files as they stand;
- the files before the design's changes, as [`specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes`](/specs/methodology/working-files/design-document/applying-and-committing.md#the-files-before-the-designs-changes) gives them;
- for a Search's places, the files as the commit that Search names held them.

A place a check read must resolve. How much of it must is decided by the questions:
- **Report cut short?** Whether the place's report was cut short. Such a report binds nothing ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)), and its entry is appended whatever its places name.
- **Held by the Assignments?** Whether a research report's Assignments hold the place. Such a place names what the check was pointed at. The check may not have read it, and it may stand in no version.
- **In a design document?** Whether the place lies in a design document. A steer may have changed the design since the check read it, and no earlier version of a working file is kept. So a keyed part missing now may have stood when the check read it. The design document's sections are the ones its form gives it, which a steer leaves standing.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Report cut short?, Held by the Assignments?, In a design document?

| Report cut short? | Held by the Assignments? | In a design document? | Must Resolve |
|---|---|---|---|
| true | - | - | nothing |
| false | true | - | nothing |
| false | false | true | the file and the section |
| false | false | false | the file, the section and the keyed part |

A check before the apply that reads a step's Draft names the Draft in the design document.
