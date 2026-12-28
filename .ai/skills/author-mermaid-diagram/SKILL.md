---
name: author-mermaid-diagram
description: Author or edit a Mermaid diagram. Use when adding a diagram to a document, changing an existing one, or when a content change may have left a diagram stale. Covers where a diagram goes and the form it takes, its sources and the references back to it, how it is rendered before it ships, the layout traps that only appear on render, and where the checks of a diagram against its host file and its sources are found.
---

# Authoring a Mermaid diagram

`specs/methodology/diagrams.md § Diagrams` sets what a diagram is, where it goes, its form, what it may show, and how a diagram and its sources refer to each other. This skill is how a diagram gets drawn and rendered within those rules: the steps, and the layout failures that recur along the way. How a diagram is checked against its sources and its host file stands in `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency`, which the steps cite.

## Workflow

**Find where it helps its reader most.** Weigh first whether it earns its place, by `§ When not to add one`. Then place it as `specs/methodology/diagrams.md § Diagrams` has a diagram placed.

**Check every label against the host file before drawing.** A diagram shows only what its host file names, as `specs/methodology/diagrams.md § Diagrams` has it. Write its source as the same section has it written, its notation, its layout engine and its styles among it. Before you draw, judge each label, the drawing against the host file's prose, and anything you collapsed, as `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency` has each judged.

**Give it its caption and its sources, and refer to it from each source.** Write the fields and the references back as `specs/methodology/diagrams.md § Diagrams` has them. Add the reference back in the same change. Once the diagram and the references back stand in their files, check their form with `python -B .ai/skills/audit-specs/scripts/audit-specs.py --check-scope`. Take in what it reports as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

**Render it and look at it.** Rendering is required, as `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency` has a reader render a diagram. Run this skill's `scripts/author-mermaid-diagram.py` from the project root, then open each exact PNG path it reports. For design work, pass the active design's scratch directory, as `specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File § A Design's Folder` places script output there.

    python <skill-dir>/scripts/author-mermaid-diagram.py --render-diagrams path/to/file.md --output-directory .ai/tmp/<owning-skill>/<design>/scratch/
    python <skill-dir>/scripts/author-mermaid-diagram.py --list-diagrams path/to/file.md              # list selectable block numbers
    python <skill-dir>/scripts/author-mermaid-diagram.py --render-diagrams path/to/file.md --block 2 --output-directory .ai/tmp/<owning-skill>/<design>/scratch/  # one block, by the number --list-diagrams shows

The script strips markdown blockquote prefixes, so a diagram drafted inside a quoted design note renders the same as one already checked in. It renders with the local `mmdc` executable required by `setup-spec-of-record`. If rendering fails, take the failure in as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in, then report the local diagnostic.

The filename combines a readable source path and heading lineage with a short source identifier. See example `§ Workflow § Example of colliding diagram render names`. Every successful render creates a new PNG with a numeric suffix, beginning at 1 for that stem in the destination directory. See example `§ Workflow § Example of naming a diagram render`. The script deletes no earlier render, so the requester owns cleanup. Standalone callers can choose a directory or use the default `.ai/tmp/author-mermaid-diagram/`.

Then take in each defect the render shows as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Judge what only the render shows, as `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency` has it judged. `§ Layout traps` says how to fix what the render shows.

### Example of naming a diagram render

#### Example Introductions

**Records:**
  - **Name:** naming-a-diagram-render \
    **Purpose:** Example to follow \
    **Expected Behavior:** Open the exact numbered path reported for each render.

#### Specimen

Two renders of the same Request Flow block in an empty directory have the same stem, derived from the block's Spec of Record address. Their names end in `-1.png` and `-2.png`. Both remain available for comparison.

### Example of colliding diagram render names

#### Example Introductions

**Records:**
  - **Name:** colliding-diagram-render-names \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Include the source path when naming a render. \
    **Warning Sign:** Two files share the basename `architecture.md`. \
    **Consequence:** One render overwrites the other.

#### Specimen

Naming by basename alone once let two files both called `architecture.md` write to the same PNG. Rendering one deleted the other's output as stale, while reporting success.

## Layout traps

A layout trap is invisible in the source and obvious on render. The traps, by what the render shows:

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

### Example of mistaking a source node for the root

#### Example Introductions

**Records:**
  - **Name:** mistaking-a-source-node-for-the-root \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give the node an incoming edge, if one is accurate. For something that applies *at* other nodes rather than flowing into them, draw an undirected link from each of those nodes to it, as `Validate -.- Audit`. The renderer ranks the second node of a link lower than the first, so the node no longer stands above the flow. The link also asserts no direction the prose never claims. \
    **Warning Sign:** A node floats to the top, reading as the diagram's root. \
    **Consequence:** A reader starts at the wrong node.

#### Specimen

The checkout drawing has arrows from Audit to Validate and Charge, and from Validate to Charge. Audit has no incoming edge. In a top-down rendering, it appears alone at the top, above the actual starting point, Validate, even though auditing applies throughout.

### Example of placing a caveat above its flow

#### Example Introductions

**Records:**
  - **Name:** placing-a-caveat-above-its-flow \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Fix the floating node. The caveat follows it down. \
    **Warning Sign:** A caveat or exception renders above the flow it qualifies. \
    **Consequence:** The reader encounters the qualification before its subject.

#### Specimen

An edge from Policy to Receive order carries the label "Manual approval required". Policy has no incoming edge. So the renderer puts Policy and its caveat above Receive order. Readers see the exception before they see the order it qualifies.

### Example of drawing a forbidden relationship

#### Example Introductions

**Records:**
  - **Name:** drawing-a-forbidden-relationship \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Draw no edge at all and let the separation carry it, with the reason in the caption. \
    **Warning Sign:** A crossed or negated edge still reads as a connection. \
    **Consequence:** The rendered connection contradicts the intended separation.

#### Specimen

A drawing connects Guest to Billing settings with a dashed line labeled "no access". At ordinary reading size the line is visible before its label. It depicts a route the permissions rule excludes.

### Example of stacking a list as a cluster

#### Example Introductions

**Records:**
  - **Name:** stacking-a-list-as-a-cluster \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Draw the list as `§ Draw structure, not lists` has one drawn. `direction LR` inside the subgraph *sometimes* works, and is unreliable for the reason `§ What you cannot control` gives. \
    **Warning Sign:** A subgraph renders as a tall column dominating the image. \
    **Consequence:** The list occupies space needed for relationships.

#### Specimen

A subgraph titled "Export formats" contains CSV, JSON and XML with no edges between them. In the top-down rendering the choices stack vertically and occupy more height than the export process.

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
    **Expected Behavior:** Shorten the label, and move the detail to the caption. \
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

One diagram draws the queue `orders-in` in its intake container and again in its fulfillment container. The intake box is labeled "Order queue: pending intake". The fulfillment box is labeled "Order queue: awaiting dispatch". The labels describe two stages as if they were different queues.

### Example of losing contrast on a dark theme

#### Example Introductions

**Records:**
  - **Name:** losing-contrast-on-a-dark-theme \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Give each style that sets a `fill` a `color` too, so the text and its background are chosen together. \
    **Warning Sign:** Styling vanishes or turns illegible under a dark theme. \
    **Consequence:** The reader cannot distinguish text from its node.

#### Specimen

The node sets a dark navy fill and inherits a dark text color. Its label "Review payment" is legible in the light-theme rendering but disappears against the navy fill in the dark-theme rendering.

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
    **Expected Behavior:** Confirm the edge on the render, since the source is valid either way. Retarget it to a specific node inside the subgraph if it looks wrong. \
    **Warning Sign:** Edges to or from a subgraph's own ID lay out oddly. \
    **Consequence:** The reader can mistake the destination of an edge.

#### Specimen

Submit connects to the Payment subgraph's own ID. The rendered arrow lands on the border between Authorize and Capture. A reader cannot tell which payment operation receives the request.

## What you cannot control

**Subgraph placement order.** Mermaid has no setting for it. So the layout engine may silently invert a diagram whose meaning depends on one subgraph reading before another. See example `§ What you cannot control § Example of using an invisible link to order subgraphs`. The only reliable fixes are structural: merge the subgraphs, put the ordering in the labels where a reader cannot miss it, or accept that this subject does not want to be two subgraphs. `§ When not to add one` says what a diagram that keeps fighting this is telling you.

**`direction` inside a subgraph, reliably.** The documented rule is that if any node in a subgraph is linked from outside it, the subgraph's own `direction` is ignored, and the subgraph inherits the parent graph's. In practice, the directive may be honored anyway, depending on which layout engine is running. That is worse than its not working at all. The diagram looks right, and is one renderer change away from silently reflowing. Check the render rather than trusting the directive, and do not build a diagram whose readability rests on it.

**Which renderer the reader gets, unless you pin it.** Pin the layout engine in the diagram's front matter, as `specs/methodology/diagrams.md § Diagrams` has every diagram name its engine. See example `§ What you cannot control § Example of pinning the diagram layout engine`. Pin *before* tuning a layout. Engines disagree enough that a layout perfected under one can arrive broken under another, and tuning against an unpinned default means tuning against a moving target. Expect pinning to change what you already have, and re-render immediately after adding it.

### Example of using an invisible link to order subgraphs

#### Example Introductions

**Records:**
  - **Name:** using-an-invisible-link-to-order-subgraphs \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Encode required ordering in the structure or labels. \
    **Warning Sign:** The subgraphs stand where they stood before the link was added. \
    **Consequence:** The engine can reverse the apparent sequence.

#### Specimen

One subgraph holds A. Another holds B with an edge to B2. An edge also runs from B2 to A, so the renderer puts the subgraph holding B first. The author adds `A ~~~ B`, the invisible link, to put the subgraph holding A first. The link only constrains the rank of the nodes it joins, and the edge already ranks B above A. So the subgraphs stay as they were. Flipping `TD` to `LR` only moves the problem to the other axis.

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

Take in what the render shows as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. `§ Layout traps` covers what has already bitten this project. For anything else, look in the upstream documentation: the flowchart syntax, and a diagram's front matter configuration, at the version `specs/methodology/external-references.md § External References [Name: Mermaid]` pins, and the pages it links to.

Treat what you find there as a candidate, not an answer. Documented behavior and observed behavior diverge often enough to matter. `§ What you cannot control` shows it of a subgraph's `direction`. `§ What you cannot control § Example of using an invisible link to order subgraphs` shows it of an invisible link. Either costs less to test than to argue about. Render it and look.

## Embedding hazard

A diagram drafted inside a quoted block in another document, such as a proposal or a design note, can end with the closing quotation mark glued to its fence. That line closes no fence, so the block runs on into what follows. See example `§ Embedding hazard § Example of joining a closing quote to a diagram fence`. Put the closing quote on its own line, or drop the quote wrapper around blocks that contain fences.

`--list-diagrams` checks the draft for it: it warns of a closing fence with a quotation mark attached, and of a block nothing closes. Take in each warning as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in.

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

Draw a group of nodes with no edges between them as `specs/methodology/diagrams.md § Diagrams` has a list drawn, in one node. The diagram then gets smaller and reads faster. It also stops depending on layout behavior you cannot control, since a layout engine stacks unconnected nodes wherever it likes. Tell such a group as `specs/methodology/semantic-check-methods/diagram-currency.md § Diagram Currency` has one told.

## A new diagram changes the existing ones

Check a new diagram against every existing one of its set, for each convention `specs/methodology/diagrams.md § Diagrams` has a set's diagrams share. The breaches that recur:
- See example `§ A new diagram changes the existing ones § Example of changing an arrow convention`.
- See example `§ A new diagram changes the existing ones § Example of changing the meaning of green`.
- See example `§ A new diagram changes the existing ones § Example of renaming an order across diagrams`.

Where two diagrams disagree, bring both to one convention as `specs/methodology/diagrams.md § Diagrams` has it. That usually means editing something already shipped. Do it anyway, in the same change. The cost of the fix rises with each diagram added. The alternative is a reader learning a grammar that is only locally true.

### Example of changing an arrow convention

#### Example Introductions

**Records:**
  - **Name:** changing-an-arrow-convention \
    **Purpose:** Issue to recognize \
    **Expected Behavior:** Use one edge convention for the same relationship. \
    **Warning Sign:** One drawing uses directed edges and another uses undirected edges. \
    **Consequence:** Readers infer a change in flow.

#### Specimen

The same cross-cutting thing was drawn with directed arrows in one diagram and undirected links in another. That told a reader it flowed *into* the pipeline in one place, and claimed no flow at all in the other.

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
    **Warning Sign:** One order has several labels. \
    **Consequence:** Readers infer a distinct concept for each label.

#### Specimen

A start node called "Order placed", "An order", and "A customer order" across diagrams is as many concepts to a reader who does not already know they are one.

## When not to add one

A diagram is a standing liability, so add one only where it earns its place as `specs/methodology/diagrams.md § Diagrams` has one earn it. Before adding one to a set that already has some, compare it with each of them.

Watch for the diagram that fights its own layout. Take in what its renders show as `specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § What Sets the Work § Receiving Feedback` has feedback taken in. Two or three honest attempts that all render misleadingly are usually evidence about the subject, and not about the tool. The subject does not want to be a picture. The prose that motivated it may already say the thing perfectly well.
