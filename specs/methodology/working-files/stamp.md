## A Stamp

A stamp lets a later reader tell whether content has changed since a check passed on it, so nothing has to be cleared by hand. It is written as a UTC timestamp and a content hash separated by a space. See example [`§ A Stamp § Example of writing a validation stamp`](#example-of-writing-a-validation-stamp). The stamp's parts are:
- **The timestamp.** A date and time as RFC 3339 writes one ([`specs/methodology/external-references.md § External References [Name: RFC 3339]`](/specs/methodology/external-references.md#external-references)), in UTC, to the second, ending in `Z`, as `YYYY-MM-DDThh:mm:ssZ`, so stamps written on different machines compare without a time zone.
- **The content hash.** SHA-256 of the file's text, after dropping the lines that hold the fields and the sections the form leaves out. The text is encoded as UTF-8 with line-feed line endings. Where the form takes in other files beside the one holding the stamp, the hash runs on over each of them after that text, in the sorted order of their paths. Each file gives its path on a line of its own, written from the project's root with forward slashes. A file that stands then gives its text, encoded the same way. A file that is gone gives its path alone. The hash is written as `sha256:` followed by the digest's first sixteen hexadecimal characters, lowercase. The hash detects a change, and is not meant to resist tampering.

The form a stamp is used in names the field holding the stamp, the fields and sections the stamp leaves out and the other files it takes in:
- **Its own field.** The stamp always leaves out the field holding it, since writing the stamp must not change the hash.
- **Another field.** The stamp leaves out any field whose change the check does not concern, as [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) leaves out a design's Status.
- **A section.** A form may leave out a section, from its heading to the next heading of its level. The form may keep named lines of that section.
- **Another file.** The stamp takes in another file where what the check passed on lies in that file too, as [`specs/methodology/working-files/checks-report/reports-stamp.md § A Report's Stamp`](/specs/methodology/working-files/checks-report/reports-stamp.md#a-reports-stamp) takes in the files a design changed.

### Example of writing a validation stamp

#### Example Introductions

**Records:**
  - **Name:** writing-a-validation-stamp \
    **Purpose:** Example to follow \
    **Expected Behavior:** Separate the UTC timestamp from the content hash with a space.

#### Specimen

`2026-09-29T14:05:12Z sha256:3f9a0c1b2d4e5f60`
