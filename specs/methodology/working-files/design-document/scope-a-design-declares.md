## The Scope a Design Declares

The scopes a design may declare are the rows of this section's table, each a scope of the tree of scopes ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)). [`specs/methodology/working-files/design-document/parts-of-a-design-document.md § Parts of a Design Document [Part: Scope]`](/specs/methodology/working-files/design-document/parts-of-a-design-document.md#parts-of-a-design-document) says when a design declares its Scope. What each Scope bounds a change to:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope

| Scope | Bounds the change to |
|---|---|
| `canon-specs` | the files of `canon-specs`, and the overviews of `specs` above it |
| `application-specs` | the files of `application-specs`, and the overviews of `specs` above it |
| `code` | the files of `code`, the application's code, which the application specs govern ([`specs/methodology/code.md`](/specs/methodology/code.md)). A design changing code has no other Scope |
| `documentation` | the files of `documentation` |
| `other` | the files of `other`, and any file outside the scope |

A step may reach a standing file, by a place its What names, or a directory its What names as created under. Each lies in one of these:
- within the bound of the design's Scope;
- in `documentation` or `other`;
- outside Spec of Record's scope;
- in code whose annotation lines alone the design edits, as [`specs/methodology/code.md § Changing Code § The Route of a Change`](/specs/methodology/code.md#the-route-of-a-change) has a design edit them where it renames or moves a heading, a file or a key they name.

No step names a working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). The bound is read from the design's Scope alone, never from the scope of a file it names.
