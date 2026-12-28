## Which References Are Allowed

The specifications are layered by what governs what:

```
specs/AGENTS.md
  └ specs/methodology/
      └ specs/application/
          └ product/
              └ technical/
```

The rules of [`specs/AGENTS.md`](/specs/AGENTS.md) and of the methodology reach the files in Spec of Record's scope, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs`](/specs/methodology/scope/what-spec-of-record-governs.md#what-spec-of-record-governs) sets. A product spec and a technical spec divide their subject as [`specs/methodology/spec-placement/product-or-technical.md § Product or Technical`](/specs/methodology/spec-placement/product-or-technical.md#product-or-technical) has it.

A parent directory is read before the directories under it, as [`specs/methodology/scope/progressive-disclosure.md § Progressive Disclosure`](/specs/methodology/scope/progressive-disclosure.md#progressive-disclosure) has the specs browsed. Each level is understood from what stands above it, so a deeper file cites up for a shared rule or for what governs it. A reference points down only to say that something below exists and what it is for.

Code is governed by the specs rather than being a layer of them. This section's table is the whole permission for references from these specs, from code, from the skills' scripts and their tests, and from [`specs/AGENTS.md`](/specs/AGENTS.md) and [`specs/architecture.md`](/specs/architecture.md). Files outside that set refer to these specs under their own rules. The project's root `AGENTS.md` is one, but for the section Spec of Record adds to it. That section follows the canon's rules, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File`](/specs/methodology/scope/what-spec-of-record-governs.md#the-rules-that-reach-a-file) has it.

No spec other than the working-files document, every file under `specs/methodology/working-files/`, names a working file ([`specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File`](/specs/methodology/working-files/kinds-of-working-file.md#kinds-of-working-file)). No working file is committed, so its name would point a reader at nothing. [`specs/AGENTS.md`](/specs/AGENTS.md) names the working files its procedures act on. It is agent instructions rather than a spec.

A product spec names the technical files behind its capabilities in its `technical-specs` front matter key ([`specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md § Naming the Technical Files Behind a Capability`](/specs/methodology/spec-placement/naming-the-technical-files-behind-a-capability.md#naming-the-technical-files-behind-a-capability)). The key's entries are labels and no references. So this section's table does not reach them.

What a reference may name depends on where it is written. Each row its source matches grants what that row lists. A row granting a registered skill or a file of one grants it whole, never a section of it. A spec names a skill only to say that it exists and what it is for. A skill cites up for the canon's rules and for a rule more than one skill needs, and holds only its own, as [`specs/methodology/scope/rules-and-skills.md § Rules and Skills`](/specs/methodology/scope/rules-and-skills.md#rules-and-skills) has each rule placed. So no section of a skill holds a rule a spec would need.

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Order:** any \
**Hit Policy:** Collect \
**Conditions:** From \
**Annotations:** Why \
**Why:** A product, a technical or a methodology spec matches the row of its own layer and the row granting the root `AGENTS.md`. Written Unique, each layer's row would restate the root `AGENTS.md` grant. A change to that grant would then be made in each of those rows. A methodology spec, a registered skill's script and a test of one each match a row for each purpose their references serve, so a change to what one purpose grants edits no row holding another's. No row grants an application spec a methodology spec, [`specs/AGENTS.md`](/specs/AGENTS.md) or [`specs/architecture.md`](/specs/architecture.md), though such a reference would point up. The reason is its subject. An application spec's subject is the product, and how a spec is authored is no part of it. So a reader of the product has no use for the authoring rule behind a sentence. Each of those files holds how specs are authored: [`specs/AGENTS.md`](/specs/AGENTS.md) the methodology's own rules, and [`specs/architecture.md`](/specs/architecture.md) how the methodology lays the specifications out. An application spec's `**Construct:**` field is the one citation of the methodology it makes.

| From | May refer to | Why |
|---|---|---|
| A product spec | another product spec | a technical spec cited from a product spec would make a promise depend on its own implementation |
| A technical spec | another technical spec, a product spec | |
| A methodology spec | another methodology spec, [`specs/AGENTS.md`](/specs/AGENTS.md), [`specs/architecture.md`](/specs/architecture.md) | an application spec cited from a methodology spec would make a rule depend on the document it governs |
| A methodology spec | the skills' directory, a registered skill or a file of one, the code the skills share, the code of a script's tests, and the folder of those tests' fixture files or a file of it, naming what applies its rules | |
| [`specs/AGENTS.md`](/specs/AGENTS.md) | any spec, a registered skill or a file of one | |
| [`specs/architecture.md`](/specs/architecture.md) | [`specs/AGENTS.md`](/specs/AGENTS.md), any spec, a registered skill or a file of one | |
| "A product spec", "A technical spec", "A methodology spec" | the project's root `AGENTS.md` as a whole file, never a section of it | a spec relies on none of the file's sections, since the project owns the file, as [`specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs § The Rules That Reach a File`](/specs/methodology/scope/what-spec-of-record-governs.md#the-rules-that-reach-a-file) has it |
| A `**Construct:**` field, in any spec | the section defining the construct its instance is of, wherever it sits | a construct is what an application spec's own content is authored as. Each instance is held to its construct's definition ([`specs/methodology/modeling-constructs.md § Defining Constructs`](/specs/methodology/modeling-constructs.md#defining-constructs)) |
| Code the application specs govern | a product spec, a technical spec, or a section of one, never a record, naming what it carries out or checks with an app-spec annotation ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)) | a section gives the why with the what, where a record alone gives the what. Reading a little past the minimum closes the gaps in knowledge that make a narrow reading cost more than it saves |
| A registered skill's script, or the code the skills share | [`specs/AGENTS.md`](/specs/AGENTS.md) or a methodology spec, or a section of one, naming where a copy it holds takes its values from, with a canon-spec annotation ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)) | |
| A registered skill's script, or the code the skills share | a section of [`specs/AGENTS.md`](/specs/AGENTS.md) or of a methodology spec, naming the rule a unit carries out where the unit decides nothing a check tests, with a canon-spec annotation ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)) | |
| A registered skill's script, or the code the skills share | a check's record, naming the check a unit carries out, with a canon-spec annotation ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)) | |
| A registered skill's script, or the code the skills share | the section an applicable table entry enforces, where the check has no record, with a canon-spec annotation ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)) | |
| A test of a skill's script | the record of the check the test holds, with a canon-spec annotation ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)) | |
| A test of a skill's script | the section its applicable table entry enforces, where the check the test holds has no record, with a canon-spec annotation ([`specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § Citing From Code`](/specs/methodology/sourcing-and-citation/writing-a-reference.md#citing-from-code)) | |
