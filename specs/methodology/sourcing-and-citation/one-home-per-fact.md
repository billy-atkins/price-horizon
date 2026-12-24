## One Home Per Fact

Every rule, definition, or design principle that could matter in more than one place has exactly one home: the file whose subject matter it most specifically belongs to. Every other place that needs it cites that home. No other place restates, re-derives or re-explains it in words of its own.

**Why the discipline is strict.** Two correct copies of a rule read identically on the day they are written. They diverge later, when one is edited and the other is not. Nothing about reading either copy reveals that the other exists.

**Repeated citations.** Several files may cite the same home. One home exists so that many places can cite it.

**Citing a rule where it applies.** A place applying another file's rule, definition or principle cites it where it applies, a point-of-use citation. A sentence cites one rule, as [`specs/methodology/sourcing-and-citation/writing-a-citation.md § Writing a Citation § Where a Citation Sits`](/specs/methodology/sourcing-and-citation/writing-a-citation.md#where-a-citation-sits) has a sentence making several claims split. The citing place may add what only it can say, each in a sentence of its own: how the rule applies there, and why it matters there. It says how the rule applies wherever an agent reading only that place would apply the rule wrongly. It says why the rule matters there where [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) has a why owed. Clean-as-you-go is one principle in a home garage, a commercial kitchen and a medical facility. What it asks of the hands, and what hangs on it, differ in each. A sentence may instead apply a rule in one clause with its citation, in the words "as X has it". Where the citing place adds neither how the rule applies nor why it matters, a bare citation is enough. A bare citation is enough too where a citation only routes a reader or lists a source, as a row of an index does. Such a citation applies no rule.

**A citation in a step.** The citation belongs to each step applying the rule. The rule is then in mind when the work is done rather than left to an earlier reading. A playbook's steps link to the detailed procedures they carry out in the same way. A step carried out from a playbook entry or a table row that cites the rule has the citation there already. An index that only routes to rules stands in for no step's citation.

**What a citing place never adds.** A citing place never adds a rule of its own about the cited subject. That would make a second home with a citation attached. A duty that would hold wherever the rule applies belongs in the rule's home. A duty that holds only because of the citing place's own subject is that place's application of the rule.

Before adding a paragraph that states a general rule, check whether that rule already has a home. If it does, cite it as this section describes. If not, place it deliberately, never in the file that happened to need it first. The next place that needs it can then cite it rather than restate it. A rule several places use and none owns has its home in a section of its own, at the lowest altitude covering every use. A home above every use overstates how far the rule reaches. Each place relying on it cites it. Where it sits gives its scope. Placed in a folder, its scope is that folder and every folder beneath it. Where such a section sits:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** Its uses lie in, A section encloses them all? \
**Annotations:** Why \
**Input Values:**
  - Its uses lie in: "one file", "several files, [`specs/AGENTS.md`](/specs/AGENTS.md) and a methodology spec among them", "several files otherwise"

| Its uses lie in | A section encloses them all? | Where it sits | Why |
|---|---|---|---|
| "one file" | true | beside them, under the nearest section enclosing them all | |
| "one file" | false | at the file's top level | |
| "several files otherwise" | - | in a file unit of its own in the narrowest folder covering them ([`specs/methodology/spec-placement/where-a-file-goes.md § Where a File Goes`](/specs/methodology/spec-placement/where-a-file-goes.md#where-a-file-goes)) | |
| "several files, [`specs/AGENTS.md`](/specs/AGENTS.md) and a methodology spec among them" | - | in a file unit of its own in [`specs/methodology/`](/specs/methodology) | [`specs/AGENTS.md`](/specs/AGENTS.md) and the methodology may both cite a file there ([`specs/methodology/sourcing-and-citation/which-citations-are-allowed.md § Which Citations Are Allowed`](/specs/methodology/sourcing-and-citation/which-citations-are-allowed.md#which-citations-are-allowed)) |

### One Case to a Sentence

A sentence stating a rule at the rule's home states one case of one rule, a rule as [`specs/methodology/glossary/glossary.md`](/specs/methodology/glossary/glossary.md) defines it. A case is one set of conditions and the outcome it takes. A change to one case then edits no sentence stating another case, or another rule. A table cell and a list item are each a sentence, judged on its own. So is each further sentence within one. A clause applying another section's rule, with its citation, is not a second case. A case's why is no case. It sits where [`specs/methodology/spec-style/rules-what-and-why.md § A Rule's What and Why`](/specs/methodology/spec-style/rules-what-and-why.md#a-rules-what-and-why) places it. A sentence a careful reader could count either way meets the rule. A sentence holding several cases is split as [`specs/methodology/spec-style/clear-prose.md § Clear Prose`](/specs/methodology/spec-style/clear-prose.md#clear-prose) directs. A rule whose cases outgrow prose is written as the construct [`specs/methodology/modeling-constructs.md § When to Use Which`](/specs/methodology/modeling-constructs.md#when-to-use-which) sends it to.

See example [`§ One Home Per Fact § One Case to a Sentence § Example of one payment rule in one sentence`](#example-of-one-payment-rule-in-one-sentence). See example [`§ One Home Per Fact § One Case to a Sentence § Example of one payment rule across two sentences`](#example-of-one-payment-rule-across-two-sentences). See example [`§ One Home Per Fact § One Case to a Sentence § Example of combining payment obligations`](#example-of-combining-payment-obligations). See example [`§ One Home Per Fact § One Case to a Sentence § Example of separating payment obligations`](#example-of-separating-payment-obligations). See example [`§ One Home Per Fact § One Case to a Sentence § Example of combining disposition and retention`](#example-of-combining-disposition-and-retention). See example [`§ One Home Per Fact § One Case to a Sentence § Example of separating disposition and retention`](#example-of-separating-disposition-and-retention).

#### Example of one payment rule in one sentence

##### Example Introductions

**Records:**
  - **Name:** one-payment-rule-in-one-sentence \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** State each payment outcome in its own sentence. \
    **Warning Sign:** One sentence covers both a claim with a receipt and a claim without one. \
    **Consequence:** Editing either case changes the sentence that states the other.

##### Specimen

"An approved claim is paid where its receipt is attached, and held otherwise." states both cases of the payment rule.

#### Example of one payment rule across two sentences

##### Example Introductions

**Records:**
  - **Name:** one-payment-rule-across-two-sentences \
    **Purpose:** Example to follow \
    **Expected Behavior:** Give each case of the payment rule its own sentence.

##### Specimen

"An approved claim is paid where its receipt is attached. Where its receipt is missing, the claim is held." is one rule in two sentences.

#### Example of combining payment obligations

##### Example Introductions

**Records:**
  - **Name:** combining-payment-obligations \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Write independently changeable rules separately. \
    **Warning Sign:** One sentence answers when, how and to whom payment is made. \
    **Consequence:** Changing one obligation edits the home of the others.

##### Specimen

"An approved claim is paid within ten days, by bank transfer, to the claimant's account."

#### Example of separating payment obligations

##### Example Introductions

**Records:**
  - **Name:** separating-payment-obligations \
    **Purpose:** Example to follow \
    **Expected Behavior:** Give each obligation its own statement.

##### Specimen

- "An approved claim is paid within ten days."
- "An approved claim is paid by bank transfer."
- "An approved claim is paid to the claimant's account."

#### Example of combining disposition and retention

##### Example Introductions

**Records:**
  - **Name:** combining-disposition-and-retention \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Keep the disposition rule independent of retention. \
    **Warning Sign:** The sentence decides the claim and the retention period. \
    **Consequence:** Changing retention touches the disposition rule.

##### Specimen

"An approved claim is paid where its receipt is attached and held otherwise, and its receipt is kept for seven years."

#### Example of separating disposition and retention

##### Example Introductions

**Records:**
  - **Name:** separating-disposition-and-retention \
    **Purpose:** Example to follow \
    **Expected Behavior:** State each disposition case and the retention period separately.

##### Specimen

"An approved claim is paid where its receipt is attached. Where its receipt is missing, the claim is held. Its receipt is kept for seven years."

## A Definition and Its Instances

A form, whether a construct or a record type, is defined once, at one home. Each use of the form is an instance, setting only the values its definition allows. Nothing is defined at the point of use. An object sets the properties its class defines in the same way. This is [`§ One Home Per Fact`](#one-home-per-fact) applied to forms. It is also DRY as Andrew Hunt and David Thomas first wrote it, in "The Pragmatic Programmer": every piece of knowledge has one authoritative representation.

**Knowledge and its shape.** What one definition holds is one piece of knowledge, whatever shape each use takes. A shape is one chosen view of the knowledge, and it decides nothing. The same knowledge in several shapes keeps one home. The other shapes are kept in sync with it, as [`specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync`](/specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md#keeping-specs-in-sync) keeps them. Different knowledge sharing a shape keeps separate definitions. Each then changes on its own. Sharing a definition between two things that only look alike couples them, and the first change to one breaks the other. As Sandi Metz has it in "The Wrong Abstraction", duplication is far cheaper than the wrong abstraction.

**A citation as composition.** A point-of-use citation is composition by reference. The rule it cites applies where it is cited, as if written there. The citation names the rule at the place it applies. It brings no structure of its own. So two citations never bring rival versions of one fact ([`§ One Home Per Fact`](#one-home-per-fact)). Two mixins can bring them. A definition implementing an interface does so by such a citation: its Implements field ([`specs/methodology/modeling-constructs.md § Defining Constructs § Interfaces and Members`](/specs/methodology/modeling-constructs.md#interfaces-and-members)), which the audit checks.

**A sub-definition.** A sub-definition holds everything its base holds and more, never less. A subclass extends its class in the same way. A sub-definition is earned by what it adds. A use that leaves some of a definition's parts unused, its optional parts among them, is an instance of that definition, never a definition of its own.

**Choosing how related things are defined.** Related things are defined by whether a change to one must reach the other. A form is never typed by its looks. Duck typing types an object by its looks. An application's technical specs choose the same way, among one service or class, a base and its specializations, and separate ones. How related things are defined:

**Construct:** `specs/methodology/modeling-constructs.md § Constructs § Decision Table` \
**Conditions:** A change to one must reach the other \
**Input Values:**
  - A change to one must reach the other: "every change", "only some changes", "no change"

| A change to one must reach the other | How they are defined |
|---|---|
| "every change" | one definition, each use an instance of it |
| "only some changes" | a base definition holding what they share, each a sub-definition of it |
| "no change" | separate definitions, however alike they look |
