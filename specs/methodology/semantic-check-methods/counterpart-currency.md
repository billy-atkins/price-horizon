## Counterpart Currency

This check reads a product file against the technical files that build its capabilities.

The reader makes a pass of each kind over each pairing:
- **From the product file's list.** The reader takes the product file's `technical-specs` front matter as the map and reads both sides. [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability) says which file holds that front matter.
- **For an entry that cites nothing back.** The reader takes each candidate the script lists, an entry naming a technical file that cites nothing in that product file. [`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability) says which of two things such an entry is, and reading decides between them. This pass takes judgment, so it is easy to skip.
- **From the technical side.** The reader takes each candidate the script lists, a technical file referring to a section of a product file whose list does not name it. The finding is a file that builds one of that product file's capabilities and is missing from its list. A reference made in passing is no finding.

**What is no finding.** The two sides are meant to overlap, as [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical) explains. The finding is a side that has stopped doing its own job.
