## The Scope a Design Declares

A design declares its Scope as it is formed, and keeps it. The scopes a design may declare are the rows of this section's table, each a scope of the tree of scopes ([`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs)). What each Scope bounds a change to:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Scope

| Scope | Bounds the change to |
|---|---|
| `canon-specs` | the files of `canon-specs`, and the overviews of `specs` above it |
| `application-specs` | the files of `application-specs`, and the overviews of `specs` above it |
| `code` | the files of `code`, the application's code, which the application specs govern ([`specs/methodology/code.md`](/specs/methodology/code.md)); a design changing code's only Scope |
| `documentation` | the files of `documentation` |
| `other` | the files of `other`, and any file outside the scope |

Every standing file holding a place a step's What names, and every directory a step's What names as created under, lies within the bound of the design's Scope, or is a file of `documentation` or `other` or a file outside the scope, or is code whose annotation lines alone the design edits, as [`specs/methodology/code.md § Changing Code`](/specs/methodology/code.md#changing-code) has a design retitling a heading. No step names a working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). The bound is read from the design's Scope alone, never from the scope of a file it names.
