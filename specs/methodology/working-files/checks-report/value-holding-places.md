## A Value Holding Places

A field of a report may hold places. A field holding several writes them as a list, one place to an item. A field holding one place writes that place alone. Each place is a citation, as [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation) writes one. It cites a file, a section within a file, or a part a keyed instance holds.

One place covers another where it is that place or holds it:
- a file covers each of its sections;
- a section covers each section beneath it;
- a part a keyed instance holds covers itself alone.

Each place is matched as it is cited.

**Whether a place resolves.** A place names what its check read. So its file, the section it names and the part it names must exist in a version of the files that check could read:
- the files as they stand;
- the files as the last commit held them;
- for a Search's places, the files as the commit that Search names held them.

**A place in a design document.** A design document is read for its sections, and never for a part a keyed instance in it holds. No earlier version of a working file is kept, so such a part could not be looked up. A check before the apply that reads a step's Draft cites the Draft in the design document.

**A report cut short.** It binds nothing ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)). So it is settled and its entry appended whatever its places name, even a place some design has since removed.
