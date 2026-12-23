## A Value Holding Places

A field of a report holding places holds them as a list, one place to an item, each a citation, as [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#writing-a-citation) writes one, of a file, of a section within one or of a part a keyed instance holds, or, where the field holds one place, that citation alone. One place covers another where it is that place or holds it:
- a file covers each of its sections;
- a section covers each section beneath it;
- a part a keyed instance holds covers itself alone.

Each place is matched as it is cited.

A place names what its check read, so it resolves where its file, the section it names and the part it names exist in a version of the files that check could read: the files as they stand, as the last commit held them, or, for a Search's places, as the commit that Search names held them. A part a design document's keyed instance holds is not looked up: no earlier version of a working file is kept, so a design document is read for its sections, and not for a part one holds. A check before the apply that reads a step's Draft cites the Draft in the design document. A report cut short binds nothing ([`specs/methodology/working-files/checks-report/check-ending.md § Check Ending`](/specs/methodology/working-files/checks-report/check-ending.md#check-ending)), so it is settled and its entry appended whatever its places name, a place it cites that any design has since removed among them.
