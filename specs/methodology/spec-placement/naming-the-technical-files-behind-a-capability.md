## Naming the Technical Files Behind a Capability

A product spec file may open with a YAML front matter block ([`specs/methodology/external-references.md § External References [Name: YAML]`](/specs/methodology/external-references.md#external-references)). The block's `technical-specs` key lists the technical files that build the file's capabilities. In a product document laid out as a folder, each file unit's own front matter names the technical files behind that file's capabilities ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)). See example [`§ Naming the Technical Files Behind a Capability § Example of listing the technical files for a capability`](#example-of-listing-the-technical-files-for-a-capability).

The key holds a list of file paths from the project root, written exactly as they appear anywhere else. The list is sorted in plain character order. So the order is never a judgment call and never signals importance. `technical-specs` is kebab-case ([`specs/methodology/spec-placement/kebab-case-conversion.md § Kebab-Case Conversion`](/specs/methodology/spec-placement/kebab-case-conversion.md#kebab-case-conversion)), as every front matter key here is.

An entry of the list is a label. It is no reference. It names a file, never a heading. It is never wrapped in the backtick-and-`§` form of a Spec of Record address.

**Reference Key:** State \
**Required:** Meaning

| State | Meaning |
|---|---|
| Omitted | Either the file has no technical implementation and never will, or it does but no target has been identified yet. Nothing is asserted about the technical side either way. |
| Populated | One or more file paths named. The ordinary case, once a target is known. |

**Direction.** `technical-specs` appears only in a product spec, never in a technical one. It points one way, from product to technical. Product specs govern. Technical specs exist to make them true. There is no reciprocal list.

**How this differs from an `index.md`.** An `index.md` gives breadth within one directory, as [`specs/methodology/spec-placement/index-architecture-detail.md § Index, Architecture, Detail`](/specs/methodology/spec-placement/index-architecture-detail.md#index-architecture-detail) has it. `technical-specs` gives depth across directories for one specific file. It lives inside the product file it describes, and names the bounded set of technical files needed to understand how that file's capabilities are built.

**Reading it.** Before changing a technical file, read the product sections it cites and the product files that name it. Identify the result each technical passage supports. A named file can provide context, address only part of a promise or serve several capabilities. Look for a product account of each result even where neither side links to the other. A link to one result leaves coverage of the others to check.

A link identifies relevant text. It cannot establish what runs. Judge claims about current behavior under [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical).

**Writing it.** A product spec is usually written before any technical content implementing it exists. State the capability in prose with no technical reference of any kind. Leave `technical-specs` omitted. Naming a file before real technical work exists to name would be a guess dressed as a fact. When technical content is later written to fulfill a capability, add that file to the product file's list. The technical prose cites the product section it implements. Keep both. The list locates the file and the citation identifies the particular promise it addresses.

**An entry that cites nothing back.** A technical file the list names may cite no section of that product file. Where the technical file makes no promise the product file states, it is context a capability depends on, and the list may name it. Where it makes one, its citation of the product section is missing.

### Example of listing the technical files for a capability

#### Example Introductions

**Records:**
  - **Name:** listing-the-technical-files-for-a-capability \
    **Purpose:** Example to follow \
    **Expected Behavior:** Place the sorted project-relative paths in the product file's front matter.

#### Specimen

```yaml
---
technical-specs:
  - specs/application/technical/example-data-model.md
  - specs/application/technical/example-service/example.md
---
```
