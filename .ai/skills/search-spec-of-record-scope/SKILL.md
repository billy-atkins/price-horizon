---
name: search-spec-of-record-scope
description: Search the files of Spec of Record's scope and the code for where something is. Use to find every place referring to a section, a keyed part or a file, before retitling or moving it. Use it for every section referred to with the places referring to it, or for the lines a Spec of Record address names. Use it for every use of a term, a phrase or an identifier in any form. Use it for the units of code that define, call, construct, extend or implement a name, or carry an annotation. Use it to check whether a fact already has a home or a rule is stated twice, by finding the places that say the same thing in other words. Use it to find every place a flaw in formatting or structure stands. It answers over the operative files as they stand unless you name another target, such as a commit's files, the tests' fixture files or working files you name. Use it before writing a regular expression of your own, which matches a mention as readily as a reference and finds no passage worded differently.
---

# Searching Spec of Record's scope

A change to a fact reaches every place citing it, and `specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact` has a fact live in one home with every other place citing that home. So most of what a change reaches is found by asking which places refer to a place. This skill answers that question, and the others its kinds of search give, from an index of the files, by its script.

Rules of the methodology send an agent here:
- **A heading retitled.** Its title and every reference naming it change in the same edit (`specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading`). The search lists the places referring to it.
- **A change's zoom-out.** It reaches every passage referring to what the change touches, and every passage still stating what the change replaced (`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § The Zoom-Out`). The search lists the referring passages, and ranks candidates for the passages still stating what was replaced.

The shared search package exposes its public names in `.ai/skills/lib/spec-of-record/search/__init__.py`. Other skills call those names directly. This skill's script runs the search for an agent. `§ Where its output goes § The serving process` says what answers a search. The search knows nothing of who asked. `§ Workflow` says what a search by meaning sets apart. `§ What a search by meaning does not find` says what it leaves unranked.

The search's code also supplies the candidates used by the reading methods. `candidate_groups` returns grouped specification candidates for the supplied tree. `list_candidates` returns implementation candidates for that tree. `construct_candidates` searches the texts supplied by the construct reader, including a proposed revision. The audit commands format these results for their selected scope.

## Workflow

Launch the script as `specs/methodology/skills/registered-skills.md § Registered Skills § Running a registered skill` directs. The search works out for itself which languages the project's code is written in: those the stack names, those its files' extensions show, and those added by setup's `--add-language`. Where no stack names a code root, it reads the project's source files all the same, leaving out ignored files, vendored output and nested repositories. A place it gives in such a file shows where code stands. It does not show that the code is the application's, which only a code root the stack names settles. Take in what the script reports missing as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Where a language's support is missing, run setup's `--prepare-languages`, since the search installs none itself (`§ What the search requires`).

**Choose the kind of search.** `specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search` says which kinds give every place and which a part of a ranking. The kinds of search, each an action of the script:

**Reference Key:** Kind \
**Required:** Action, Finds

| Kind | Action | Finds |
|---|---|---|
| citers | `--show-citers` | the places referring to a section, a keyed part or a file |
| cited sections | `--show-cited-sections` | the sections, keyed parts and files referred to, with the places referring to each |
| lines | `--show-lines` | the lines a Spec of Record address names |
| terms | `--show-term-uses` | the uses of a word, a phrase or an identifier |
| code structure | `--show-code-structure` | the units of code whose syntax shows a structure, for a name |
| meaning | `--show-similar-passages` | the places saying the same as a passage, or as a section named by its Spec of Record address, in other words |
| pattern | `--show-pattern-matches` | the places a regular expression matches |

Use `--show-pattern-matches` only as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § How a Search Is Asked` allows a regular expression, for a flaw such as a doubled space or a Spec of Record address broken across lines. A term, a citer and a structure each have a search of their own.

A search by terms finds a phrase's words in whatever form each takes, in their order. How it finds them:
- **Together.** The words stand one after another.
- **Apart.** The words stand in one sentence with other words between. Each such place is marked, as `§ A Place` has it.

See example `§ Workflow § Example of finding a phrase across intervening words`. So a search finds more than a regular expression would, and its asker spends no reading to find the rest. Asked with `--exact`, it finds only the words standing together, and does no work to find the others. Whether a search asks for exact is decided by its purpose, as `specs/methodology/working-files/checks-report/search.md § Search § Who Asks for Exact` has each kind of search ask.

Words stand apart only where prose stands, and the standards say what prose and a sentence are. Where prose stands in Markdown:
- a paragraph, whose lines CommonMark joins into one run;
- a field's value in a record form, which its hard line break ends;
- a table's cell, as GitHub Flavored Markdown reads it (`specs/methodology/external-references.md § External References [Name: GFM]`).

In code, prose stands in a comment and a docstring, as the language's grammar reads them. A comment wrapped over lines is read as one run. `§ Workflow § A Fenced Block's Prose` says where prose stands in a fenced block.

Each paragraph, field's value, cell, comment and docstring bounds its own words. Within each, a sentence is bounded as Unicode Standard Annex #29, Unicode Text Segmentation, bounds it (`specs/methodology/external-references.md § External References [Name: UAX #29]`). So words in two sentences, two cells, two rows, two items of a list or two fields of a record are never one phrase's. Code outside its comments, and a heading, hold no prose, and there a phrase's words are found together alone. Only the words a searcher writes apart may stand apart. So an identifier written as one word, such as `TypeScript`, keeps its words together.

**Trace a Gherkin step.** Search for its words in the `.feature` file and binding, then use code structure to find the implementing method (`specs/methodology/code.md § Tests`).

**Read a code structure result.** Take it in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Inspect its Coverage, in the form `§ Search Result` gives it, even when there are no places. Only verified coverage can establish absence. Where the Coverage holds a gap, the matches given remain usable. Repeat the query after the recovery action the gap names.

**Choose the files to answer over.** A search answers over one target, named with `--target`, and its result holds places of that target alone. `specs/methodology/working-files/checks-report/search.md § Search § Search Targets` gives each target and the files it covers. `specs/methodology/working-files/checks-report/search.md § Search § Which Target a Search Asks` gives the target of a search naming none. How the files of a target are taken:
- **As they stand.** A file not yet committed is among them.
- **As a commit held them.** The commit is the one `--commit` names. With none named, it is the last commit. In a project with no last commit, a search naming none reads the copy `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes` describes, and its result holds an Apply Copy.
- **Working files.** They are those under the paths `--paths` names.

A search ranks within its target alone, so no fixture file's text bears on the places a search of the operative files gives or on their order. To find a fixture that fits a new test, ask for the fixture files, by a search by meaning for what the fixture should hold or by a search by terms for a word it should hold.

The search takes the operative files by the scopes of the tree of scopes (`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`). It takes the code among them as `specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § Scopes [Name: code]` names it. A search of a commit's files takes the tree of scopes, the stack's code roots and the fixtures' folder as the commit held them, and one of the copy's files as the copy holds them.

A search of the working files is refused where it is given no path. It takes a path only where `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File` has the working files sit. It never reads its own scratch space. So a caller bound in what it may read, as a reviewer is (`specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Who Checks What and Why § What a Review Reads`), names the working files it may read and is given no place outside them.

**Choose the target a design's work asks of.** Take it from `specs/methodology/working-files/checks-report/search.md § Search § Which Target a Search Asks`. Where that section has the search name a commit, name it with `--commit`.

**Run the script from the project root, or from a copy of the project's files to search the copy.** Give the Spec of Record address, the term, the passage or the expression in quotes. See example `§ Workflow § Example of selecting a search operation`. Name with `--output` the file the search writes its answer to, which every search of places requires. Its places then never enter your context until you read them. `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder` says where to put that file. `§ Where its output goes` says what the search does with it.

To stop the project's serving process, run the script with `--dispose-serving-process`, from the project root:

```text
python <skill-dir>/scripts/search-spec-of-record-scope.py --dispose-serving-process
```

What a dispose does is as `§ Where its output goes § The serving process` has it. Once the command returns, no process the search started stands in the project's serving folder, so the folder can be removed at once.

`--paths` takes files and folders, and the search then answers over those alone. `--exact` asks a search by terms for exact, and no other kind of search takes it. A Spec of Record address is given as `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form` writes one for a place in another file, without its backticks, and loose white space in it is squeezed. A structure is one of `defines`, `calls`, `constructs`, `extends`, `implements`, `references` and `annotated-with`.

**Read the result's file when you choose, and as much of it as you need.** The script prints where it wrote the file and the count of its places. It then prints whether they are every place or a part of a ranking. For a search by code structure it prints instead whether the Coverage is verified, unverified or incomplete, and a line for each gap. It never prints the places themselves. Where it found no place, it prints the notes saying why. Take in what the result says as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. The file holds every place, in the form `§ Search Result` states. A place is a place to read and never a finding. If the result file is missing, ask the same search again. The search gives the answer it kept where `§ Where its output goes` has it still stand, and computes a fresh one otherwise.

**Read which state of the files a result answered for.** Every result holds a snapshot code (`specs/methodology/glossary/glossary.md`) in its Snapshot. `§ Search Result` says what the code stands for, and which commit a result names. The code is built one way whatever the target. So the files a commit held and the files as they stand take one code where each file holds the same.

`--show-snapshot-code` gives the present code of a target, read fresh from its files. It takes `--target`, `--commit` and `--paths` as a search does. The code it gives equals a result's code while no file of the target holds anything new. Once one does, the two differ. A file whose time of change alone moved leaves the code as it was. What a changed code means is its caller's to decide.

What the code does not show:
- **A change its file's size and time do not show.** A file whose content changed while its size and its time of change did not is not read again. The code then repeats what the index holds, as every answer does.
- **The operative files behind a search of the working files.** The code of such a search never stands for the operative files the search reads its places against.

**Read where a question named nothing.** The search tells its caller where a question names nothing to ask of. What names nothing:
- a Spec of Record address that names no place among the files the search reads;
- a term or a passage that reduces to no word;
- a path the search is narrowed to under which no file of its target stands.

The rest of the answer stands, and no place is given for what names nothing. The result's Notes say which case it is and of what. The script prints a line for each. A script calling the search reads them from the result it is given. Take in what they say as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

**Read where each place stands.** Each place is written in the form `§ A Place` states: a Spec of Record address with its lines, and what its lines stand in. A caller that wants no place of a given section, none beneath it, or none in a table tells them by this and leaves them out itself.

**Read a citation with the rule that uses it.** A local rule can leave its general obligation at the single home that states it (`specs/methodology/sourcing-and-citation/one-home-per-fact.md § One Home Per Fact`). At the point of use, that obligation contributes to what the local statement means (`specs/methodology/sourcing-and-citation/one-home-per-fact.md § A Definition and Its Instances`). `§ Workflow § A Citation's Search Evidence` says what a citation adds to a search by meaning.

**Read more of a ranking where you need it.** A search by meaning ranks each sentence as well as each passage, and gives the passage a sentence stands in. A place it leaves out may still say the same thing. `--limit` says how many places it gives. Without it, the search gives twenty. `--start` says the place of the ranking it gives them from. Without it, that is the start of the ranking. Parts asked one after another make up the one ranking, no place twice and none missed, while the files stand as they do. A caller that will leave places out asks for more. A caller that has read a part asks for the part after it.

**Ask a search by meaning with a statement.** `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Measure Twice, Cut Once § How a Search Is Asked` has it asked so. See example `§ Workflow § Example of finding the lending rule for unpaid charges`. Asked a passage closing on a question, the search ranks nothing and writes no result. It stops as a usage error, telling you that it ranks by wording and to ask again in the words a rule answering the question would use. Take in that refusal as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, then ask again as it says. See example `§ Workflow § Example of asking a ranked search a question`. A passage holding a question within it and closing on a statement is ranked as any other, and so is a section's Spec of Record address.

**Know what a search by meaning does when asked by a Spec of Record address.** Given a section's Spec of Record address in place of a passage, it gives others and not the one it was given. The ranking holds neither that section nor a place whose section refers to it. The places referring to it are listed apart in the Notes, whole and the same with every part, since each may rely on the section and not restate it. Given a passage, the search sets no place apart.

**Read what the result says of its places.** Its Notes say more of a place than its Spec of Record address does:
- a place that only relates to what was asked: a place referring to a section within it, a section above it, a part of it or its file;
- a `technical-specs` entry, which is a label and no reference (`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`);
- an annotation, with the unit of code it stands over;
- a heading path that stands more than once in its file, with how many times and at which lines;
- each file of code no structure was searched in.

Headings sharing a parent may not share a title (`specs/methodology/sourcing-and-citation/titling-a-heading.md § Titling a Heading`). Where a file breaks that rule, the search still reads what each heading of the shared path holds. A Spec of Record address holding the path names what those headings hold together, and a place under any of them is written as the path with its own lines. Read each section the note names.

**Record a search where another rule sets its form.** A search made for a design's check or its research is recorded as `specs/methodology/working-files/checks-report/search.md § Search` has it. That rule governs the record, and this skill's result is no part of a report.

### A Citation's Search Evidence

A search by meaning ranks the passage a citation stands in by the passage's own words. What the citation adds to them is decided by the answers to the questions:
- **Citation resolves?** Whether the citation names a place that stands.
- **Applies one statement?** Whether the words around the citation show which one statement of the cited section the passage applies.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Citation resolves?, Applies one statement? \
**Default Output:** the names of the cited file and section, read as words of the passage

| Citation resolves? | Applies one statement? | What the Citation Adds |
|---|---|---|
| true | true | the names of the cited file and section, read as words of the passage. A search matching the cited statement can also find the passage, and one matching the passage can find the statement |

### A Fenced Block's Prose

What a fenced block names decides how the search reads it, and so where prose stands in it. Where the project does not select TypeScript or C#, only the comments opening a block of it are read. The result's Notes then say so and name the command that selects the language.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** The block names

| The block names | The block is read as |
|---|---|
| "Markdown" | Markdown, with prose where prose stands in Markdown |
| "Python", "TypeScript", "C#" | that language's code, with prose in its comments and docstrings |
| not("Markdown", "Python", "TypeScript", "C#") | text holding no prose |

### Example of selecting a search operation

#### Example Introductions

**Records:**
  - **Name:** selecting-a-search-operation \
    **Purpose:** Example to follow \
    **Expected Behavior:** Choose the operation, the query, the target and the paths for the question.

#### Specimen

```text
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-citers "specs/methodology/code.md § Citing the Specs From Code" --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-cited-sections --paths specs/methodology/skills --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-lines "specs/AGENTS.md § Writing specs" --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-term-uses "design frame" --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-term-uses "design frame" --exact --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-code-structure calls parse_citation --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-similar-passages "A fact lives in one home, and every other place cites it." --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-similar-passages "A fact lives in one home, and every other place cites it." --limit 40 --start 21 --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-pattern-matches "§  +" --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-term-uses "design frame" --paths specs/methodology .ai/skills --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-term-uses "design frame" --target committed-operative-files --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-similar-passages "A design document one of whose steps names a working file in its What." --target current-fixture-files --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-term-uses "design frame" --target working-files --paths .ai/plans/design-specs --output <file>
python <skill-dir>/scripts/search-spec-of-record-scope.py --show-snapshot-code --target committed-operative-files
```

### Example of asking a ranked search a question

#### Example Introductions

**Records:**
  - **Name:** asking-a-ranked-search-a-question \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Phrase the query as a possible rule. \
    **Warning Sign:** The passage ends in a question. \
    **Consequence:** The command returns a usage error and writes no ranking.

#### Specimen

When does a member lose the right to take anything out?

### Example of finding the lending rule for unpaid charges

#### Example Introductions

**Records:**
  - **Name:** finding-the-lending-rule-for-unpaid-charges \
    **Purpose:** Example to follow \
    **Expected Behavior:** Give the ranking a statement with the meaning of the desired rule.

#### Specimen

Asked "Someone with unpaid charges above five pounds may not take anything out until they settle up.", the search returns the library's rule "A member owing more than five pounds borrows nothing until the debt is cleared." among its first forty places.

### Example of finding a phrase across intervening words

#### Example Introductions

**Records:**
  - **Name:** finding-a-phrase-across-intervening-words \
    **Purpose:** Example to follow \
    **Expected Behavior:** Distinguish consecutive matches from matches with intervening words.

#### Specimen

Ask for `run again`. The sentence "is run again" contains the consecutive phrase. In "runs each Search again", other words intervene, so the result is marked `words apart`. With `--exact` only the sentence holding the consecutive phrase is returned.

## What the search requires

Every search first checks everything the search requires, whichever kind was asked for. It stops where any is missing, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires` has a script stop where no other path gives the same answer. The model's files are installed by `--install-model`. A Python package is installed by setup's update of the private environment. `--check-requirements` lists them at any time.

A search by meaning compares passages by what they say. A small language model, run on this machine, turns each passage and each sentence into a vector, a list of numbers, and passages saying the same thing get vectors that lie close together. So the search needs that model's files, a Python package to run the model, and one to find the vectors nearest a passage's. It also needs a parser for each language of code it reads as code. `--install-model` downloads the model's files to where `§ Where its output goes` has them sit, so they are set up once on the machine and every search of the project finds them. It is the one action that reaches the network. No search sends text off the machine or downloads anything.

A search of committed files reads the commit, or the copy standing in for it. It reports the outcome of the read. What it does is decided by the answers to the questions:
- **Read from the copy?** Whether the search names no commit, the project has no last commit, and a design keeps the copy `specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes` describes.
- **In a repository the search can read?** Whether the project's folder, or one above it, holds a Git repository.
- **Outcome of the committed read.** What came of the operation that reads the requested commit.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Read from the copy?, In a repository the search can read?, Outcome of the committed read \
**Input Values:**
  - Outcome of the committed read: "executable absent", "other launch failure", "command failed", "content unreadable", "success"

| Read from the copy? | In a repository the search can read? | Outcome of the committed read | The search |
|---|---|---|---|
| true | - | - | answers |
| false | false | - | stops and identifies the missing repository |
| false | true | "executable absent" | stops and gives the Git installation or PATH remedy |
| false | true | "other launch failure" | stops and identifies the command and operating-system error |
| false | true | "command failed" | stops and identifies the command and Git's diagnostic or exit status |
| false | true | "content unreadable" | stops and identifies the file or object Git could not supply |
| false | true | "success" | answers |

A search of the operative files or of the fixture files as they stand, or of the working files, answers the same whatever these conditions hold.

## Where its output goes

A search answers over the files it is run in. It finds them as the nearest folder at or above the working directory that holds this skill, which is the project root or the folder of a copy of the project's files. So the same files give the same answer wherever they stand, a copy kept beneath the project's working files among them.

The indexes sit in `.ai/tmp/search-spec-of-record-scope/`, this skill's scratch space, beside those files, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Scratch Space` gives a skill one. Deleting an index costs the next search nothing but the time to build it again. A `results/` folder an earlier version of the search left there is stale output, which nothing reads. The search deletes it as it next brings its index up to date. Deleting the model's files stops every search needing them until `--install-model` installs them again. The scratch space can be deleted whenever no search runs, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Serving Process` has it.

The search keeps an index of the operative files and an index of the fixture files, each a file of its own:

**Reference Key:** Index \
**Required:** Holds, Read By

| Index | Holds | Read By | Why |
|---|---|---|---|
| `index.sqlite` | the operative files, and each working file a search was given | a search of the operative files, as they stand or as a commit held them, and a search of the working files | Working-file searches resolve Spec of Record addresses against the operative files. |
| `fixture-files-index.sqlite` | the fixture files | a search of the fixture files, as they stand or as a commit held them | |

Neither index holds a file of the other's kind. So a search ranks within its target as `§ Workflow` has it. An index keeps each target's files apart. It holds one commit's files at a time.

The first use of an index, over a project's files or a copy of them, builds it whole and says how long it took. Each later run reads only the files that changed. Bringing an index up to date reads each changed file's text and computes no vector. So a search by terms, by a heading, by a Spec of Record address or by a structure computes none. A search by meaning computes the vectors its ranking lacks before it ranks. The first time, that takes minutes for the operative files. The index keeps the vectors for every later search. When a vector was computed never changes a ranking.

The model's files sit in this skill's scratch space at the project root, and every worktree of the project uses them there. Any other copy of the project's files holds its own. The file `active-model` in that scratch space names the folder holding them. Where no such file stands, the folder is `model/`. `--install-model` keeps the files standing there where they can embed a passage offline. Otherwise it downloads them afresh to a folder of its own, checks that they work offline, and only then names that folder in `active-model`. It then removes each older folder of them. One a process still holds open is left for a later run to remove.

The search writes no result of its own and keeps none. A search asked through its code gives its answer to its caller in memory, and writes no file. A search run from the command line writes its whole answer to the file its caller names with `--output`. It replaces that file in one operation, so no reader opens a result half written. A writing that fails leaves the file as it stood. The file is its caller's. The search never reads, moves or deletes it. Each part of a ranking is a result of its own. A search by terms asked for exact is a result apart from the same search asked by default.

The search keeps an answer it computed in the index it read. Whether it keeps one is decided by what was asked and by whether the grammar of a file was missing, so the answer went without that file's comments:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** What was asked, Grammar missing? \
**Annotations:** Why \
**Input Values:**
  - What was asked: "a search by meaning", "the code structure `constructs`", "any other search"

| What was asked | Grammar missing? | The answer | Why |
|---|---|---|---|
| "a search by meaning" | - | is not kept | it ranks over every content its index holds, so each part of a ranking is computed as it is asked |
| "the code structure `constructs`" | - | is not kept | it reads the classes every content its index holds defines |
| "any other search" | true | is not kept | the same question is computed anew once the grammar is there |
| "any other search" | false | is kept | it rests on the files of its Target alone |

What it keeps the answer under:
- what was asked: the Kind, the Query, whether a search by terms asked for exact, the Target with the Commit, and the paths the search was narrowed to;
- the selection of code languages the index holds for the Target;
- the snapshot code of the files it answered over;
- a code of its own reading, built from what the search's own script, each module of the shared code it imports and `specs/methodology/modeling-constructs.md` hold, with the Python running it, the form of its index and the name of its model;
- for a search of the working files, the snapshot code of the operative files as they stand, which it reads what its places refer to against.

Asked the same again while each of those stands, the search gives the answer it kept and computes nothing anew. Where any differs it computes anew. Nothing reads the kept answers but the search.

The search's tests leave nothing in this scratch space. Each test searches a project it writes within the tests' run folder, which `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run` sets, builds its index there, and writes each result it asks for to a file within that folder. So a run of the tests leaves no index in the scratch space of the project or of any copy of its files. The tests read the model's files where they sit and write none. A serving process a test starts serves the project the test wrote, and keeps its own folder and every file it writes within the run's folder. The test's teardown disposes of it, and where the test's process ends before its teardown, the process ends with it, as `§ Where its output goes § The serving process` has it. A run of the tests, as it starts, ends each serving process an earlier run left within the run's folder, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Script Tests § A Run` has it, and none serving another project. So no later run finds a test's serving lock held.

### The serving process

One process serves the searches of the project's own folder. It holds them in one queue and runs them one at a time, in the order they arrive. It keeps the model loaded between them. So they share the one limit `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § The Limit on Searches` sets, however many callers ask at once.

The search's code is the process's client, and acts for its caller. `§ Where its output goes § The serving process § What Answers a Search` says when it asks the process. `§ Where its output goes § The serving process § A Served Search` says what it does with the search from there.

The process is a service on the machine's own address. It keeps the files it is found and reached by in `.ai/tmp/search-spec-of-record-scope-process/`, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Skill's Serving Process` gives a skill's serving process a folder. The files are:
- its serving lock, held for its life;
- its address, which names the process and holds the key a request must bear;
- a record of the search it runs;
- a record of the last process that failed before it was ready, holding the reason.

The process answers no request made without that key. No search answers over that folder's files.

The process stands down where a search is asked of it once the search's own code has changed, as its Transitions have it. The next process answers that search, running the code as it then stands. So no answer comes from code the files no longer hold.

A dispose, run by `--dispose-serving-process`, has the process stand down and waits for it to end. The process finishes the search it is running where that search finishes within a minute. Where it does not, the dispose ends the process outright. `§ Where its output goes § The serving process § A Served Search` says what becomes of each search the process held.

A watcher, a small process started beside the serving process, ends the serving process outright on its own account. It does so even while the running search keeps the serving process from answering anything. When the watcher does so:
- **A search has run for more than an hour.** It takes that search as one that never ends.
- **The process of the test that started it has ended.** It takes the running search as disposed of.

Every process serving the project, the one starting it, the process itself and its watcher, works from the folder holding the search's own code, never from the serving folder. A process ended outright ends with each process it started, a git process its search runs among them. So once a process has ended, nothing it started holds the serving folder open.

From starting on, the process answers its liveness check. It answers its readiness check as ready only while idle or searching, whatever the search it runs is doing. The states it moves through, their guards and timers reading the facts `§ Facts` declares:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § State Machine` \
**Table Name:** States

| State | Description | Initial | Terminal |
|---|---|---|---|
| waiting for the lock | started while another process holds the project's serving lock, waiting for it | true | false |
| starting | holding the serving lock, its address written, coming to be ready | false | false |
| idle | running no search and holding no file of the scratch space open | false | false |
| searching | running the searches it holds | false | false |
| standing down | its address kept, finishing any search it runs, each search queued behind it withdrawn, each finished or withdrawn status kept as `§ Facts [Name: statuses kept]` has it kept | false | false |
| ended | the process gone, its serving lock freed | false | true |

**Table Name:** Transitions

| From | To | Trigger | Guard |
|---|---|---|---|
| waiting for the lock | starting | it takes the serving lock | none |
| waiting for the lock | ended | another process's address is written | none |
| waiting for the lock | ended | at started at + @"PT1M" | none |
| starting | idle | it comes to be ready | none |
| starting | ended | it fails before it is ready | none |
| starting | ended | at started at + @"PT1M" | none |
| starting | standing down | it is disposed of | none |
| idle | searching | a search is requested | code = "as started" |
| idle | standing down | a search is requested | code = "changed" |
| searching | standing down | a search is requested | code = "changed" |
| searching | idle | none | searches held = 0 |
| idle | standing down | it is disposed of | none |
| searching | standing down | it is disposed of | none |
| standing down | ended | none | searches held = 0 and statuses kept = 0 |
| idle | ended | after @"PT15M" | none |
| waiting for the lock | ended | its test's process ends | none |
| starting | ended | its test's process ends | none |
| idle | ended | its test's process ends | none |
| searching | ended | its test's process ends | none |
| standing down | ended | its test's process ends | none |
| starting | ended | it is ended outright | none |
| idle | ended | it is ended outright | none |
| searching | ended | it is ended outright | none |
| standing down | ended | it is ended outright | none |

#### What Answers a Search

What the search's code does with a search as its caller asks it is decided by the answers to the questions:
- **Of a worktree?** Whether the search is of a worktree of the project. Any other copy of the project's files is served as a project of its own.
- **A process found?** Whether the search's code finds a process serving the project.
- **For a test that has ended?** Whether a test asked for the search and the test's process has ended.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Of a worktree?, A process found?, For a test that has ended? \
**Annotations:** Why

| Of a worktree? | A process found? | For a test that has ended? | The search's code | Why |
|---|---|---|---|---|
| true | - | - | answers the search in its caller's own process, where it waits its turn under the worktree's own search lock | |
| false | true | - | asks the search of that process | |
| false | false | false | starts a process, waits for it to be ready and asks the search of it | |
| false | false | true | stops, saying so | no ending of the test would end a process it started |

#### A Served Search

What the search's code does with a search it asked of the serving process, decided each time something happens to the search. The facts it counts are in `§ Facts`:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** What happened, processes lost, starts failed \
**Input Values:**
  - What happened: "the process answered", "the process withdrew the search or was disposed of", "the process was lost before it ran the search", "the process was lost while it ran the search", "the search ran for more than an hour", "a process started for the search never came to be ready"

| What happened | processes lost | starts failed | The search's code |
|---|---|---|---|
| "the process answered" | - | - | gives its caller the answer |
| "the process withdrew the search or was disposed of", "the process was lost before it ran the search" | - | - | asks the search again of the next process |
| "the process was lost while it ran the search" | < 5 | - | asks the search again of the next process |
| "the process was lost while it ran the search" | >= 5 | - | stops, saying why |
| "the search ran for more than an hour" | - | - | stops, saying why |
| "a process started for the search never came to be ready" | - | < 3 | starts another process |
| "a process started for the search never came to be ready" | - | >= 3 | stops, saying why |

#### The Address Left Behind

What becomes of the process's address, decided by what ended the process:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Ended by \
**Annotations:** Why \
**Input Values:**
  - Ended by: "itself", "its watcher", "a run of the tests, as it starts", "a dispose, outright", "a search starting the next process, outright", "a crash, or anything outside the search"

| Ended by | Its address | Why |
|---|---|---|
| "itself" | the process deletes it as it ends, while it still holds the serving lock | |
| "its watcher", "a run of the tests, as it starts" | whatever ended the process deletes it afterward | an ended process leaves the same files behind whichever of them ended it |
| "a dispose, outright", "a search starting the next process, outright", "a crash, or anything outside the search" | it is left | it blocks nothing, since the next process takes the freed lock and writes its own address over it |

## A Place

Every place starts with its Spec of Record address, in the form of `specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form`. Its locator names one positive line as `line 12`, or a strictly increasing range of positive lines as `lines 12-14`. What its lines stand in follows the locator, as `§ A Place § What a place says its lines stand in` gives it. A place a search by terms finds with its words apart ends with `words apart`. A place in a result of the Kind "cited sections" then names what it refers to. The script's `--check-result` reports each place whose locator is missing or not valid.

### What a place names

A place names the narrowest thing that holds every line it gives:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Every line in one keyed part?, Every line in one section?

| Every line in one keyed part? | Every line in one section? | The place names |
|---|---|---|
| true | - | that keyed part |
| false | true | the deepest section holding its lines |
| false | false | its file |

### What a place says its lines stand in

What a place says is decided by what its lines stand in, a blank line never counted. The table's value "any other one kind of text" takes in running text, front matter, indented code and a code file's lines, for instance.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Its lines stand in \
**Input Values:**
  - Its lines stand in: "a table", "a heading", "a fenced block", "any other one kind of text", "more than one kind of text"

| Its lines stand in | The place says |
|---|---|
| "a table" | `in a table` |
| "a heading" | `in a heading` |
| "a fenced block" | `in a fenced block` |
| "any other one kind of text", "more than one kind of text" | nothing |

## Search Result

A Search Result records what a search gave, in one form whoever asked for it. `§ Where its output goes` says where it is held and when it is written to a file. A result's file holds one record of this type, in its `**Records:**`:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Record Form` \
**Plural Name:** Search Results \
**Reference Key:** Result

| Field | Unique | Required | Default Value | Values | Holds |
|---|---|---|---|---|---|
| Result | true | true | | text | the result's key, built from the kind of search, as many of the words asked as fit within 150 characters, a hash of what was asked and a hash of the result's content. So a copy whose content was changed no longer gives its key |
| Kind | false | true | | `specs/methodology/working-files/checks-report/search.md § Search § Kinds of Search` | the kind of search |
| Query | false | true | | text | what was asked |
| Exact | false | false | false | "true", "false" | of a search by terms, whether it was asked for exact, giving only where a phrase's words stand together |
| Target | false | true | | `specs/methodology/working-files/checks-report/search.md § Search § Search Targets` | the files the search answered over |
| Commit | false | where its asker named one | | text | the commit its asker named to the search, by its full name, which a search of "committed-operative-files" or of "committed-fixture-files" alone can name |
| Last Commit | false | where the Target is "committed-operative-files" or "committed-fixture-files", its asker named no commit and the project has a last commit | | text | the last commit, whose files the search answered over, by its full name |
| Apply Copy | false | where the search read the copy a design keeps | | "true" | that the files answered over were the copy's, standing in for the last commit of a project without one |
| Narrowed To | false | false | the whole | text | a list, the paths the search was narrowed to, which a search of the working files always holds |
| Snapshot | false | true | | text | the snapshot code (`specs/methodology/glossary/glossary.md`) of the files of the Target as the search answered, written as sixteen hexadecimal digits. It stands for the whole Target whatever the search was narrowed to. Where the Target is "working-files", it stands for the paths named |
| Run As | false | true | | text | what the script ran for the Query, `as asked` where it added nothing |
| Completeness | false | true | | "complete", "ranked" | within the examined coverage, whether the Places are every place of the Kind or a part of a ranking |
| Ranking Part | false | where the Completeness is "ranked" | | text | the part of the ranking the Places are, by the numbers its places hold in the ranking, as `1 to 20`; `none` where the ranking holds no place there |
| Places | false | true | | text | a list, the places to read, each given by its Spec of Record address in the form `§ A Place` states, or `none` where it found nothing. In a result of the Kind "cited sections", each item is a referring place followed by `cites` and the Spec of Record address it refers to, and the list is ordered by what is referred to |
| Coverage | false | false | unverified | text | a JSON array of gaps, or the JSON string "verified" when every requested operation was checked throughout the target. Each gap is an array of strings giving, in this order, path, variant, operation, reason and recovery action |
| Notes | false | false | none | text | a list, an item to each place the script says more of |
| Operative Snapshot | false | where the Target is "working-files" | | text | the snapshot code of the current operative files as the search of the working files read against them, written as sixteen hexadecimal digits |

The script's `--check-result` checks a result's file against this form whatever its caller named the file, each place against the form of a place, and its key against its content.

## What a search by meaning does not find

A search by meaning is held to pairs of passages by its tests. The passages belong to a body of text written for those tests, on the running of a community lending library, which stands among the tests' fixture files. Each pair is two passages of that text and one judgment: whether a search asked with one passage gives the other in the first part of its ranking, the part it gives where none is named. Where the search does not do what a reader would expect of a pair, the pair stays as a test of what the search does, and its kind of case is a limit stated here. Each limit quotes the library's text. Read on for yourself wherever one of these limits may hide what you are looking for.

**Text that is no prose.** A search by meaning ranks the prose of each section: its paragraphs, its list items and the rows of its tables. It ranks no line of a fenced block, a diagram's and an example's among them, no heading and no front matter. It ranks no passage and no sentence shorter than forty characters. See example `§ What a search by meaning does not find § Example of looking for a fenced notice in ranked prose`.

**A restatement in other words.** A place that restates a rule with almost none of its original's words may not be found. See example `§ What a search by meaning does not find § Example of missing a paraphrase of the uncollected-hold rule`.

**A rule inside a longer passage.** A matching sentence can bring its containing passage into the results. The rest of that passage can discuss another subject. Compare the particular conditions in the matched sentence, including who acts, what is counted and any exception. See example `§ What a search by meaning does not find § Example of ranking two descriptions of closing the library`.

**A place sharing the passage's words on another subject.** A place that uses the words of what was asked in another sense may be given among a ranking's first twenty places. See example `§ What a search by meaning does not find § Example of matching a desk instead of a held item`.

**A place beside the original, on the same subject.** A place in the original's own section that says something else of the same subject may be given among a ranking's first twenty places. See example `§ What a search by meaning does not find § Example of matching a neighboring renewal rule`.

### Example of looking for a fenced notice in ranked prose

#### Example Introductions

**Records:**
  - **Name:** looking-for-a-fenced-notice-in-ranked-prose \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Check fences and short paragraphs directly. \
    **Warning Sign:** The rule occurs only outside the passages ranked. \
    **Consequence:** The ranking omits the rule.

#### Specimen

The library states that umbrellas "are not carried between the shelves" only in a notice written as a fenced block, and the search gives that notice at no place of a ranking, whatever it is asked. One paragraph of the library reads, whole, "A hold costs nothing." The search gives that paragraph at no place of a ranking either, since it is shorter than forty characters.

### Example of missing a paraphrase of the uncollected-hold rule

#### Example Introductions

**Records:**
  - **Name:** missing-a-paraphrase-of-the-uncollected-hold-rule \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Read applicable files even when a wording search finds no match. \
    **Warning Sign:** The two rules use almost no common words. \
    **Consequence:** Either rule may escape a search using the other.

#### Specimen

Asked with "A held item is kept at the desk for seven days and then goes to the next member in the queue", the first twenty places miss "A reservation not picked up within a week passes to whoever is next in line."

### Example of ranking two descriptions of closing the library

#### Example Introductions

**Records:**
  - **Name:** ranking-two-descriptions-of-closing-the-library \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Compare the particular conditions of the matched sentence, who acts and what is counted among them, before calling two places one rule. \
    **Warning Sign:** A returned paragraph also discusses another duty. \
    **Consequence:** Only part of the returned paragraph may apply.

#### Specimen

The library's file on opening holds a longer paragraph. It first has the cash tin counted, and ends with the sentence "The last volunteer to leave checks that every window is latched and sets the alarm." Its file on volunteers holds the paragraph "Whoever locks up makes sure the windows are shut fast and the alarm is armed before going." Asked with either passage, the search returns the other among its first twenty places. The sentence on the windows and the alarm supplies the match in the longer paragraph.

### Example of matching a desk instead of a held item

#### Example Introductions

**Records:**
  - **Name:** matching-a-desk-instead-of-a-held-item \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Read the result before accepting it as the same rule. \
    **Warning Sign:** Results about a reading desk share words with a reservation rule. \
    **Consequence:** The result concerns a different use of the desk.

#### Specimen

Asked with "A held item is kept at the desk for seven days and then goes to the next member in the queue", the search gives the library's sentence "A desk in the reading room is kept for a reader who leaves a slip on it, until closing that day", which shares its words and says nothing of a held item.

### Example of matching a neighboring renewal rule

#### Example Introductions

**Records:**
  - **Name:** matching-a-neighboring-renewal-rule \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Check the claim each result makes. \
    **Warning Sign:** The result describes the means of renewal rather than its limit. \
    **Consequence:** A nearby passage appears relevant while answering a different question.

#### Specimen

Asked with the library's sentence "A loan may be renewed twice, unless another member is waiting for the item", the search gives the paragraph of the same section that opens "A renewal is made at the desk, by telephone or by a note through the door".

## Facts

**Records:**
  - **Name:** started at \
    **Type:** date and time \
    **Means:** the instant the serving process started

  - **Name:** statuses kept \
    **Type:** number \
    **Values:** >= 0 \
    **Means:** the number of finished or withdrawn search statuses the serving process keeps, each let go once its caller deletes it or a minute after it was set

  - **Name:** code \
    **Type:** string \
    **Values:** "as started", "changed" \
    **Means:** whether the search's own code as the files hold it, read as a search is requested, is the code the serving process started with

  - **Name:** searches held \
    **Type:** number \
    **Values:** >= 0 \
    **Means:** the number of searches the serving process holds, the one it runs among them

  - **Name:** processes lost \
    **Type:** number \
    **Values:** >= 0 \
    **Means:** the number of serving processes lost while running the one search, the latest among them

  - **Name:** starts failed \
    **Type:** number \
    **Values:** >= 0 \
    **Means:** the number of processes the search's code started for the one search that never came to be ready, the latest among them

## What went wrong before this skill

**A regular expression found mentions, not references.** See example `§ What went wrong before this skill § Example of searching for references by title words`.

**A pattern's syntax changed its meaning.** See example `§ What went wrong before this skill § Example of interpreting a literal question mark as a pattern`.

**A term was missed in another form.** See example `§ What went wrong before this skill § Example of missing variants of a term`.

**A rule stated twice was found only by luck.** See example `§ What went wrong before this skill § Example of missing a duplicate in a small sample`.

**The scripts read a file in ways that disagreed.** See example `§ What went wrong before this skill § Example of disagreeing on Markdown boundaries`.

**A search that carried on without what it needed looked whole.** Its answer came from a lesser method, held fewer places, and said nothing of it. A search now stops, as `§ What the search requires` has it.

### Example of searching for references by title words

#### Example Introductions

**Records:**
  - **Name:** searching-for-references-by-title-words \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Resolve the Spec of Record address rather than matching words alone. \
    **Warning Sign:** Ordinary sentences share the title words. \
    **Consequence:** Mentions are counted as references.

#### Specimen

A pattern built from a section's title matched every sentence using those words. Telling the references apart meant reading each match.

### Example of interpreting a literal question mark as a pattern

#### Example Introductions

**Records:**
  - **Name:** interpreting-a-literal-question-mark-as-a-pattern \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Use literal term search for literal text. \
    **Warning Sign:** The question mark makes the preceding letter optional. \
    **Consequence:** Unrelated words match.

#### Specimen

A search for the canon's literal `Bloat?` made its `t` optional and matched other words. A term given to `--show-term-uses` is never read as an expression.

### Example of missing variants of a term

#### Example Introductions

**Records:**
  - **Name:** missing-variants-of-a-term \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Include the supported variants of the term. \
    **Warning Sign:** Variants use underscores or different capitalization. \
    **Consequence:** The reported uses omit real occurrences.

#### Specimen

A search for `append entry` found neither `append_entry` nor `AppendEntry`, and a search for a term missed its plural and the abbreviation the glossary gives it.

### Example of missing a duplicate in a small sample

#### Example Introductions

**Records:**
  - **Name:** missing-a-duplicate-in-a-small-sample \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Compare passages across the governed files. \
    **Warning Sign:** The reviewer only sees pairs that happen to occur in the sample. \
    **Consequence:** A restatement elsewhere remains undiscovered.

#### Specimen

A trial over eleven files found a copy only where the reader happened to hold both passages or thought of a word they share. `--show-similar-passages` ranks passages by what they say.

### Example of disagreeing on Markdown boundaries

#### Example Introductions

**Records:**
  - **Name:** disagreeing-on-markdown-boundaries \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Use the shared Markdown reading for every script. \
    **Warning Sign:** Readers disagree on fenced blocks and repeated headings. \
    **Consequence:** The same query can inspect different text across tools.

#### Specimen

One reader of a fenced block missed a tilde fence and a fence nested in a longer one, another read an indented code block as a fence, and readers of a heading path standing more than once chose different headings. The search reads a file by the one reading every script takes, as `specs/methodology/skills/authoring-a-skill.md § Authoring a Skill` has it.
