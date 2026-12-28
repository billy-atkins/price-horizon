## A Value Holding Places

A field of a working file may hold places. A field holding several writes them as a list, one place to an item. A field holding one place writes that place alone. Each place is a citation, as [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation) writes one. It cites a file, a directory, a section within a file, or a part a keyed instance holds.

One place covers another where it is that place or holds it:
- a file covers each of its sections, and each keyed part in it;
- a section covers each section beneath it, and each keyed part in it or in them;
- a part a keyed instance holds covers itself alone;
- a directory covers itself alone, so a place in a file beneath it names the file.

Two citations name one place only where each part of them is the same: the path, the section and the keyed part.

### Whether a Place Resolves

A place in a report names what its check read. So the file, the section and the keyed part it names must exist in a version of the files that check could read:
- the files as they stand;
- the files as the last commit held them;
- for a Search's places, the files as the commit that Search names held them.

**A place in a design document.** A design document is looked up for its sections, and never for a part a keyed instance in it holds. A steer may have changed the design since the check read it, and no earlier version of a working file is kept. So a part missing now may have stood when the check read it. The sections are the ones the design document's form gives it, which a steer leaves standing. A check before the apply that reads a step's Draft cites the Draft in the design document.

**A report cut short.** It binds nothing ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)). So no place in it has to resolve, and its entry is appended whatever its places name.
