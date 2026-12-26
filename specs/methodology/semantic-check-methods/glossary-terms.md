## Glossary Terms

This check reads each use of a glossary term, and each abbreviation.

**The candidates, then what it is given in full.** Where a candidate list comes with the check, the reader takes it as a guide to where a term seems to be defined a second time. The reader then reads in full what it is given against the glossary, as [`specs/methodology/semantic-check-methods/making-a-semantic-check.md § Making a Semantic Check`](/specs/methodology/semantic-check-methods/making-a-semantic-check.md#making-a-semantic-check) has a candidate list used.

**A word used in its ordinary sense.** [`specs/methodology/glossary/glossary.md § Glossary`](/specs/methodology/glossary/glossary.md#glossary) says when a file may use a glossary word in the word's ordinary sense. Such a use is no finding.

**A term with no entry.** [`specs/methodology/glossary/writing-an-entry.md § Writing an Entry § What Earns an Entry`](/specs/methodology/glossary/writing-an-entry.md#what-earns-an-entry) says which terms earn an entry and which earn none. A term that earns none is no finding for lacking an entry, and no review observation.

**The fixes.** [`§ Glossary Terms § How Each Finding Is Fixed`](#how-each-finding-is-fixed) gives the fix of each finding.

**An abbreviation.** The script reports a recorded inside-the-house abbreviation used where it does not belong, as [`specs/methodology/audit-script-checks.md § Audit Script Checks`](/specs/methodology/audit-script-checks.md#audit-script-checks) has it. The reader reads for an abbreviation the methodology or the application coins without recording it, against [`specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation`](/specs/methodology/glossary/using-an-abbreviation.md#using-an-abbreviation). No script can tell that a short form was coined by the house.

**In an audit of the specs.** The reader is handed one unit, as [`specs/methodology/semantic-check-methods/reading-units.md § Reading Units`](/specs/methodology/semantic-check-methods/reading-units.md#reading-units) gives this check. It judges each term the unit uses against the glossary, which every reader of an audit of the specs has read.

### How Each Finding Is Fixed

The fix a finding of this check takes:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The finding, Does the different meaning keep coming up?

| The finding | Does the different meaning keep coming up? | The fix |
|---|---|---|
| a second definition of a term | - | the definition is cut, and what its file says about the term stays |
| a term used in the methodology's sense with a different meaning | false | the use is reworded |
| a term used in the methodology's sense with a different meaning | true | the side that is wrong is corrected, which may be the glossary |
| an abbreviation coined and not recorded | - | its term is spelled out in its place, as [`specs/methodology/glossary/using-an-abbreviation.md § Using an Abbreviation`](/specs/methodology/glossary/using-an-abbreviation.md#using-an-abbreviation) has an inside-the-house term written |
| a term that earns an entry and has none | - | its entry is written, as [`specs/methodology/glossary/writing-an-entry.md § Writing an Entry`](/specs/methodology/glossary/writing-an-entry.md#writing-an-entry) has one written |
| an entry of a term that earns none | - | the entry is removed. Where the term has a meaning of its own, the section using it defines it |
| an entry not written as [`specs/methodology/glossary/writing-an-entry.md § Writing an Entry`](/specs/methodology/glossary/writing-an-entry.md#writing-an-entry) has one written | - | the entry is rewritten as that section has it |
| a glossary word used in its ordinary sense, where a reader could take it for the methodology's sense | - | the use is reworded |
