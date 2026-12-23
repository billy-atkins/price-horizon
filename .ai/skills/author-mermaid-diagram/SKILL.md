---
name: author-mermaid-diagram
description: Author or edit a Mermaid diagram. Use when adding a diagram to a document, changing an existing one, or when a content change may have left a diagram stale. Covers where a diagram goes and the form it takes, its sources and the citations back to it, how it is rendered before it ships, the layout traps that only appear on render, and where the checks of a diagram against its host file and its sources are found.
---

# Authoring a Mermaid diagram

`specs/methodology/modeling-constructs.md § Diagrams` sets what a diagram is, where it goes, its form, what it may show, and how a diagram and its sources cite each other. This skill is how a diagram gets drawn and rendered within those rules: the steps, and the layout failures that recur along the way. How a diagram is checked against its sources and its host file stands in `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`, which the steps cite.

## Workflow

**Find where it helps its reader most.** Per `specs/methodology/modeling-constructs.md § Diagrams`.

**Check every label against the host file before drawing.** Per `specs/methodology/modeling-constructs.md § Diagrams`, a diagram shows only what its host file names. The same section sets the notation, a Mermaid flowchart. Before you draw, judge each label, the drawing against the host file's prose, and anything you collapsed, as `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency` has each judged.

**Give it its caption and its sources, and cite it from each source.** Per `specs/methodology/modeling-constructs.md § Diagrams`. Add the citation back in the same change. `.ai/skills/audit-specs/scripts/audit-specs.py` checks both.

**Render it and look at it.** Rendering is required. Hand-tracing Mermaid grammar catches parse errors and nothing else. A layout defect survives hand-tracing and shows on the first render. Run this skill's `scripts/author-mermaid-diagram.py` from the project root, then open each exact PNG path it reports. For design work, pass the active design's scratch directory, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File` places script output there.

    python <skill-dir>/scripts/author-mermaid-diagram.py --render-diagrams path/to/file.md --output-directory .ai/tmp/<owning-skill>/<design>/scratch/
    python <skill-dir>/scripts/author-mermaid-diagram.py --list-diagrams path/to/file.md              # list selectable block numbers
    python <skill-dir>/scripts/author-mermaid-diagram.py --render-diagrams path/to/file.md --block 2 --output-directory .ai/tmp/<owning-skill>/<design>/scratch/  # one block, by the number --list-diagrams shows

The script strips markdown blockquote prefixes, so a diagram drafted inside a quoted design note renders the same as one already checked in. It renders with the local `mmdc` executable required by `setup-spec-of-record`. If rendering fails, take the failure in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, then report the local diagnostic.

The filename combines a readable source path and heading lineage with a short source identifier. Every successful render creates a new PNG with a numeric suffix, beginning at 1 for that stem in the destination directory. The requester owns cleanup. Archiving the design removes its scratch directory. Standalone callers can choose a directory or use the default `.ai/tmp/author-mermaid-diagram/`. See example `§ Workflow § Example of naming a diagram render` and example `§ Workflow § Example of colliding diagram render names`.

Then take in each defect the render shows as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Judge what only the render shows, as `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency` has it judged. `§ Layout traps` says how to fix what the render shows.

### Example of naming a diagram render

#### Example Introductions

**Records:**
  - **Name:** naming-a-diagram-render \
    **Purpose:** Example to follow \
    **Expected Behavior:** Open the exact numbered path reported for each preview.

#### Specimen

Two renders of the same Request Flow block in an empty directory have the same citation-derived stem. Their names end in `-1.png` and `-2.png`. Both remain available for comparison.

### Example of colliding diagram render names

#### Example Introductions

**Records:**
  - **Name:** colliding-diagram-render-names \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Include the source path when naming a render. \
    **Warning Sign:** Two files share the basename architecture.md. \
    **Consequence:** One render overwrites the other.

#### Specimen

Naming by basename alone once let two files both called `architecture.md` write to the same PNG. Rendering one deleted the other's output as stale, while reporting success.

## Layout traps

Every one of these is invisible in the source and obvious on render.

**Reference Key:** Symptom \
**Required:** Case

| Symptom | Case |
|---|---|
| A node floats to the top, reading as the diagram's root | See example `§ Layout traps § Example of mistaking a source node for the root`. |
| A caveat or exception renders above the flow it qualifies | See example `§ Layout traps § Example of placing a caveat above its flow`. |
| A crossed or negated edge still reads as a connection | See example `§ Layout traps § Example of drawing a forbidden relationship`. |
| A subgraph renders as a tall column dominating the image | See example `§ Layout traps § Example of stacking a list as a cluster`. |
| A node placed beside the flow by undirected links gets dragged back into it | See example `§ Layout traps § Example of pulling a side node into the flow`. |
| An explanation or caveat drawn as a node reads as a step | See example `§ Layout traps § Example of drawing a remark as a process step`. |
| An edge label becomes a floating text box in dead space | See example `§ Layout traps § Example of detaching an edge label`. |
| Two boxes meant to be the same thing read as two different things | See example `§ Layout traps § Example of giving one object two identities`. |
| Styling vanishes or turns illegible under a dark theme | See example `§ Layout traps § Example of losing contrast on a dark theme`. |
| A success terminus looks like a failure | See example `§ Layout traps § Example of styling success as failure`. |
| Edges to or from a subgraph's own ID lay out oddly | See example `§ Layout traps § Example of routing an edge to a cluster boundary`. |

Put `classDef` before the `class` statements that reference it. Either order parses, but definition-first reads correctly.

### Example of mistaking a source node for the root

#### Example Introductions

**Records:**
  - **Name:** mistaking-a-source-node-for-the-root \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give it an incoming edge, if one is accurate. For something that applies *at* other nodes rather than flowing into them, undirected links (`A -.- B`) place it beside the spine instead of above it, and avoid asserting a direction the prose never claims. \
    **Warning Sign:** A node floats to the top, reading as the diagram's root. \
    **Consequence:** A reader starts at the wrong node.

#### Specimen

The checkout drawing has arrows from Audit to Validate and Charge, and from Validate to Charge. Audit has no incoming edge. In a top-down rendering, it appears at the top beside the actual starting point, Validate, even though auditing applies throughout.

### Example of placing a caveat above its flow

#### Example Introductions

**Records:**
  - **Name:** placing-a-caveat-above-its-flow \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Fix the floating node; the caveat follows it down. \
    **Warning Sign:** A caveat or exception renders above the flow it qualifies. \
    **Consequence:** The reader encounters the qualification before its subject.

#### Specimen

The label "Manual approval required" hangs off an unconnected Policy source. The renderer puts Policy and its caveat above Receive order. Readers see the exception before they see the order it qualifies.

### Example of drawing a forbidden relationship

#### Example Introductions

**Records:**
  - **Name:** drawing-a-forbidden-relationship \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Draw no edge at all and let the separation carry it, with the reason in the caption. Absence is the clearest way to render absence. \
    **Warning Sign:** A crossed or negated edge still reads as a connection. \
    **Consequence:** The rendered connection contradicts the intended separation.

#### Specimen

A drawing connects Guest to Billing settings with a dashed line labeled "no access". At ordinary reading size the line is visible before its label. It depicts a route the permissions rule excludes.

### Example of stacking a list as a cluster

#### Example Introductions

**Records:**
  - **Name:** stacking-a-list-as-a-cluster \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** `direction LR` inside that subgraph *sometimes* works, and is unreliable for the reason `§ What you cannot control` gives. The durable fix is usually that those nodes are a list, not a structure: collapse them into one node. \
    **Warning Sign:** A subgraph renders as a tall column dominating the image. \
    **Consequence:** The list occupies space needed for relationships.

#### Specimen

A cluster titled "Export formats" contains CSV, JSON and XML with no edges between them. In the top-down rendering the three choices stack vertically and occupy more height than the export process.

### Example of pulling a side node into the flow

#### Example Introductions

**Records:**
  - **Name:** pulling-a-side-node-into-the-flow \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Undirected links only keep a node beside the spine if *every* one of its edges is undirected. If it needs a child, it is part of the flow, not beside it. \
    **Warning Sign:** A node placed beside the flow by undirected links gets dragged back into it. \
    **Consequence:** The layout implies an unintended processing order.

#### Specimen

A Policy node has undirected links to Validate and Charge. Adding the directed edge from Policy to Escalate gives Policy a processing rank. The rendering now places Escalate beneath it as if policy evaluation were a processing step.

### Example of drawing a remark as a process step

#### Example Introductions

**Records:**
  - **Name:** drawing-a-remark-as-a-process-step \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Put statements *about* the diagram in the caption. A relationship between two nodes, a limit on the whole, a reason: none of these survive being boxed. \
    **Warning Sign:** An explanation or caveat drawn as a node reads as a step. \
    **Consequence:** The drawing suggests an action that never occurs.

#### Specimen

Receive order and Ship order are two process boxes. A third box between them reads "Orders may arrive after closing". The matching box shape makes the qualification look like a task someone performs.

### Example of detaching an edge label

#### Example Introductions

**Records:**
  - **Name:** detaching-an-edge-label \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Shorten it, and move the detail to the caption. \
    **Warning Sign:** An edge label becomes a floating text box in dead space. \
    **Consequence:** A reader cannot tell which relationship the label explains.

#### Specimen

The short edge from Verify to Release is labeled "after the nightly reconciliation confirms that every item has cleared". In the render the long label extends into the neighboring Reject branch and appears to describe that branch.

### Example of giving one object two identities

#### Example Introductions

**Records:**
  - **Name:** giving-one-object-two-identities \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Label them identically, and put the distinction in the container title or the caption. \
    **Warning Sign:** Two boxes meant to be the same thing read as two different things. \
    **Consequence:** A reader counts two distinct objects.

#### Specimen

Both diagrams name the same queue, orders-in. The intake diagram labels its box "Order queue: pending intake". The fulfillment diagram labels the same queue "Order queue: awaiting dispatch". Their subtitles describe two different stages as if they were different queues.

### Example of losing contrast on a dark theme

#### Example Introductions

**Records:**
  - **Name:** losing-contrast-on-a-dark-theme \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Always pair them. \
    **Warning Sign:** Styling vanishes or turns illegible under a dark theme. \
    **Consequence:** The reader cannot distinguish text from its node.

#### Specimen

The node sets a dark navy fill and inherits a dark text color. Its label "Review payment" is legible in the light-theme preview but disappears against the navy fill in the dark-theme rendering.

### Example of styling success as failure

#### Example Introductions

**Records:**
  - **Name:** styling-success-as-failure \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give the success state its own class. \
    **Warning Sign:** A success terminus looks like a failure. \
    **Consequence:** A reader misclassifies the outcome.

#### Specimen

The Delivered and Rejected terminals both use the red error class. A completed shipment ends at the red Delivered node, which looks like the Rejected outcome.

### Example of routing an edge to a cluster boundary

#### Example Introductions

**Records:**
  - **Name:** routing-an-edge-to-a-cluster-boundary \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Valid, but confirm on render; retarget to a specific node inside if it looks wrong. \
    **Warning Sign:** Edges to or from a subgraph's own ID lay out oddly. \
    **Consequence:** The reader can mistake the destination of an edge.

#### Specimen

Submit connects to the Payment cluster ID. The rendered arrow lands on the border between Authorize and Capture. A reader cannot tell which payment operation receives the request.

## What you cannot control

**Subgraph placement order.** Mermaid has no mechanism for it. See example `§ What you cannot control § Example of using an invisible link to order subgraphs`. So the layout engine may silently invert a diagram whose meaning depends on one cluster reading before another. The only reliable fixes are structural: merge the clusters, put the ordering in the labels where a reader cannot miss it, or accept that this subject does not want to be two clusters. If a diagram fights this more than twice, take in what its renders show as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in: that is evidence about the diagram, not about the tool.

**`direction` inside a subgraph, reliably.** The documented rule is that if any node in a subgraph is linked from outside it, the subgraph's own `direction` is ignored, and the subgraph inherits the parent graph's. In practice, the directive may be honored anyway, depending on which layout engine is running. That is worse than its not working at all. The diagram looks right, and is one renderer change away from silently reflowing. Check the render rather than trusting the directive, and do not build a diagram whose readability rests on it.

**Which renderer the reader gets, unless you pin it.** Pin the layout engine in front matter on every checked-in diagram:

See example `§ What you cannot control § Example of pinning the diagram layout engine`.

Where the engine is left unpinned, a preview extension, a hosted renderer and a local CLI can each pick a different engine. The diagram you verified is then not necessarily the one anyone else sees. Pin *before* tuning a layout, not after. Engines disagree enough that a layout perfected under one can arrive broken under another, and tuning against an unpinned default means tuning against a moving target. Expect pinning to change what you already have, and re-render immediately after adding it.

### Example of using an invisible link to order subgraphs

#### Example Introductions

**Records:**
  - **Name:** using-an-invisible-link-to-order-subgraphs \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Encode required ordering in the structure or labels. \
    **Warning Sign:** Changing the graph direction rotates the layout but leaves the relative placement uncontrolled. \
    **Consequence:** The engine can reverse the apparent sequence.

#### Specimen

`A ~~~ B`, the invisible link, constrains node rank and does not move clusters. Tested directly against subgraphs, it did not change the placement at all. Flipping `TD` to `LR` only moves the problem to the other axis.

### Example of pinning the diagram layout engine

#### Example Introductions

**Records:**
  - **Name:** pinning-the-diagram-layout-engine \
    **Purpose:** Example to follow \
    **Expected Behavior:** Declare the engine before tuning the layout.

#### Specimen

    ---
    config:
      layout: dagre
    ---
    flowchart TD

## When a render surprises you

The trap table covers what has already bitten this project. For anything else, look in the upstream documentation: the flowchart syntax, and a diagram's front matter configuration, at the version `specs/methodology/external-references.md § External References [Name: Mermaid]` pins, and the pages it links to.

Treat what you find there as a candidate, not an answer. Documented behavior and observed behavior diverge often enough to matter. The `direction` keyword inside a subgraph is documented as being ignored when any of that subgraph's nodes link outside it. One engine honors it anyway while another does not, so a diagram can look correct and be one renderer away from reflowing. Invisible links are documented as altering node positioning, and testing showed they do nothing at all to subgraph placement. Both of those cost less to test than to argue about. Render it and look.

## Embedding hazard

When a diagram is drafted inside a quoted block in another document, such as a proposal or a design note, do not end the fenced block with a closing quotation mark glued to the fence:

See example `§ Embedding hazard § Example of joining a closing quote to a diagram fence`. Put the closing quote on its own line, or drop the quote wrapper around blocks that contain fences. Grep for the pattern before shipping.

### Example of joining a closing quote to a diagram fence

#### Example Introductions

**Records:**
  - **Name:** joining-a-closing-quote-to-a-diagram-fence \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Close the fence before closing the quotation. \
    **Warning Sign:** The quote is attached to the closing fence. \
    **Consequence:** The renderer adds a phantom node containing the fence and quote.

#### Specimen

The closing line has the quote attached:

    ```"

## Draw structure, not lists

A diagram's job is showing relationships. A group of nodes with no edges between them has no relationships to show, so it is a list. Drawing a list as separate boxes spends heavy visual weight on something carrying no structural information, and crowds out the parts that do. Collapse it into one node whose label names the members. The diagram then gets smaller and reads faster. It also stops depending on layout behavior you cannot control, since a layout engine stacks unconnected nodes wherever it likes.

The check: if you deleted the edges between a set of nodes and lost nothing, they were never a structure.

## A new diagram changes the existing ones

Once a document set has more than one diagram, the diagrams are read as a family. A convention that shifts between them misleads a reader who has just learned it. Check a new diagram against every existing one for:
- **A concept drawn two ways.** See example `§ A new diagram changes the existing ones § Example of changing an arrow convention`.
- **A color that means two things.** See example `§ A new diagram changes the existing ones § Example of changing the meaning of green`.
- **One thing under several names.** See example `§ A new diagram changes the existing ones § Example of renaming an order across diagrams`.
- **Shape drift.** If terminals are stadiums in one diagram, they are stadiums everywhere.

The cost of fixing this rises with each diagram added. The fix usually means editing something already shipped. Do it anyway. The alternative is a reader learning a grammar that is only locally true.

### Example of changing an arrow convention

#### Example Introductions

**Records:**
  - **Name:** changing-an-arrow-convention \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Use one edge convention for the same relationship. \
    **Warning Sign:** One drawing uses directed edges and another uses undirected edges. \
    **Consequence:** Readers infer a change in flow.

#### Specimen

The same cross-cutting thing was drawn with directed arrows in one diagram and undirected links in another. That told a reader it flowed *into* the pipeline in one place and *out of* it in another. Pick the grammar that matches what the prose claims. Then fix the other diagram in the same pass rather than leaving the pair inconsistent.

### Example of changing the meaning of green

#### Example Introductions

**Records:**
  - **Name:** changing-the-meaning-of-green \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give a color one meaning across the set. \
    **Warning Sign:** The success color marks an intermediate result. \
    **Consequence:** The reader mistakes partial output for completion.

#### Specimen

Green, established as "finished successfully" in one diagram and then reused for an intermediate output in another, teaches the reader something false the second time.

### Example of renaming an order across diagrams

#### Example Introductions

**Records:**
  - **Name:** renaming-an-order-across-diagrams \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Use the same name when the node denotes the same thing. \
    **Warning Sign:** One order has three labels. \
    **Consequence:** Readers infer three distinct concepts.

#### Specimen

A start node called "Order placed", "An order", and "A customer order" across diagrams is as many concepts to a reader who does not already know they are one.

## When not to add one

A diagram is a standing liability. Whoever edits its sources must keep it in sync with whatever it renders, forever. That editor knows the diagram exists because each source cites it, as `specs/methodology/modeling-constructs.md § Diagrams` requires. This upkeep is a cost worth paying for a picture that shows something the prose cannot, and is not worth paying otherwise. Before adding one to a set that already has some, check whether most of it already exists elsewhere. A diagram whose only novel content is one decision, with the rest redrawn from two diagrams already in the same file, is redundancy carrying a maintenance cost.

Watch for the diagram that fights its own layout. If two or three honest attempts all render it misleadingly, take in what the renders show as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in: that is usually the subject telling you it does not want to be a picture, not the tool being awkward. The prose that motivated it may already say the thing perfectly well.
