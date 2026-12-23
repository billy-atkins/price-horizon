## A Stamp

A stamp lets a later reader tell whether content has changed since a check passed on it, so nothing has to be cleared by hand. It is written as a UTC timestamp and a content hash separated by a space. See example [`§ A Stamp § Example of writing a validation stamp`](#example-of-writing-a-validation-stamp). The fields are:
- **The timestamp.** A date and time as RFC 3339 writes one ([`specs/methodology/external-references.md § External References [Name: RFC 3339]`](/specs/methodology/external-references.md#external-references)), in UTC, to the second, ending in `Z`, as `YYYY-MM-DDThh:mm:ssZ`, so stamps written on different machines compare without a time zone.
- **The content hash.** SHA-256 of the file's text, encoded as UTF-8 with line-feed line endings, after dropping the lines that hold the fields and the sections the form leaves out. Where the form takes in other files beside the one holding the stamp, the hash runs on over each of them in turn after that text, in the sorted order of their paths, each path written from the project's root with forward slashes on a line of its own and followed by the file's text, encoded the same way, a file gone taken as its path alone. It is written as `sha256:` followed by the digest's first sixteen hexadecimal characters, lowercase. The hash detects a change, and is not meant to resist tampering.

The form a stamp is used in names the field holding the stamp, the fields the stamp leaves out and the other files it takes in. The stamp always leaves out its own field, since writing the stamp must not change the hash. It also leaves out any field whose change the check does not concern, as a design document's Validated field leaves out its Status ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)). It may leave out a section too, its heading through the next heading of its level, but for lines its form keeps, as a design document's stamp leaves out its Design Log Entries but each entry naming a report the validation review reads ([`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document)). So an entry appended after the stamp leaves it current, unless the validation review reads the report it names. It takes in another file where what the check passed on lies in that file too, as a self-review's stamp over applied work takes in the files the design's changes hold ([`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp)).

### Example of writing a validation stamp

#### Example Introductions

**Records:**
  - **Name:** writing-a-validation-stamp \
    **Purpose:** Example to follow \
    **Expected Behavior:** Separate the UTC timestamp from the digest with a space.

#### Specimen

`2026-09-29T14:05:12Z sha256:3f9a0c1b2d4e5f60`
