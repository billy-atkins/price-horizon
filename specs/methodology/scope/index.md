# Spec of Record: Scope

**Reference Key:** File \
**Required:** Description

| File | Description |
|---|---|
| `what-spec-of-record-governs.md` | The tree of scopes Spec of Record places each file in, with each scope's parent, what it holds and the paths naming it, and how a file lies in the scope naming it and in each scope above. What lies outside the scope and how a design may still change it. What the methodology's rules reach and what they leave out, code and the fixture files among them. What a reader names when it names a scope, and what reads a fixture file. Which sub-scopes a file serving several of them lies in. The drawn shape of the scope, and how the methodology governs its own files |
| `progressive-disclosure.md` | How an agent loads what a step needs when the step needs it, the glossary's terms the one file loaded ahead of need, and where the worked examples sit |
| `agent-agnostic.md` | How the methodology's instructions stay agnostic of which agent reads them |
| `rules-and-skills.md` | What the core canon and the rest of the canon, the registered skills among it, each hold, and why a methodology rule wins where a skill disagrees with it. Where a rule lives, decided by whether it is a specification rule and whether more than one skill needs it. How every rule is enforced by a check added in the same change, which rules stand without one, and how a specification rule, an operating rule in the core canon and a rule of `code.md` are each checked. Which check covers each section, which sections need none, and how the checks reading parts of a section share it. The Skipped Step record type, and its records, which give for each failure of a skipped step the sections it skips, the rule it breaks, what it leaves in the files and what catches it |
| `form-templates.md` | The one form every form template takes, a skill's and the core canon's, and its script checks |
