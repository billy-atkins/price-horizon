"""Diagrams for spec checks."""

import project_files
import record_checks
import source_text
import constructs
import record_types
import re
import reading


# @canon-spec: specs/methodology/diagrams.md § Diagrams
def diagram_findings(r, body, text_of, known, lineage, found):
    """Each diagram's form, its Caption and Sources a block of fields read through the
    one reader, and its sources referring to it back."""
    rule = "diagrams.md § Diagrams"
    lines, secs = body.split("\n"), source_text.sections(body)
    for block in reading.blocks(body):
        if block.word != "mermaid":
            continue
        start = block.opens - 1
        owner = [(lin, s) for lin, s in secs.items() if s[0] < start < s[1]]
        if not owner:
            found.append((rule, r, start + 1, "a diagram with no heading of its own"))
            continue
        dlin, (h, end) = max(owner, key=lambda x: x[1][0])
        rest = [(i, lines[i]) for i in range(h + 1, end) if lines[i].strip()]
        while rest and rest[-1][1].strip() == "---":
            rest.pop()
        if not rest or rest[0][0] != start:
            found.append((rule, r, start + 1, "a diagram's section holds something before the diagram"))
            continue
        close = block.closes - 1 if block.closed and block.closes - 1 < end else None
        rest = [(i, l) for i, l in rest if close is not None and i > close]
        first = record_types.opens_key(rest[0][1]) if rest else None
        if not first or first["key"] != "Caption" or first["indent"]:
            found.append((rule, r, start + 1, "a diagram not followed by its **Caption:**"))
            continue
        stop = rest[-1][0] + 1
        fields, after = record_types.read_block(lines, rest[0][0], 0, stop)
        keys = [f["key"] for f in fields]
        caption = fields[0]
        if any(record_checks.names_a_place(c) for c in reading.citations("\n".join(lines[i] for i in caption["lines"]))):
            found.append((rule, r, caption["line"] + 1, "a diagram's caption carries a citation"))
        if "Sources" not in keys:
            found.append((rule, r, start + 1, "a diagram's caption not followed by its **Sources:**"))
            continue
        sources = fields[keys.index("Sources")]
        if keys != ["Caption", "Sources"] or any(i for i in range(after, stop) if lines[i].strip()):
            found.append((rule, r, start + 1, "a diagram's section holds something other than its diagram, its Caption and its Sources"))
        if sources["inline"]:
            found.append((rule, r, sources["line"] + 1, "a diagram's Sources written on its key's line, not beneath it"))
        cites = []
        for it in sources["items"] or []:
            mm = re.fullmatch(r'`([^`]+)`', it["text"] or "") if it["fields"] is None else None
            if not mm:
                found.append((rule, r, it["line"] + 1, "a diagram's section holds something other than one citation per Sources bullet"))
                continue
            if not reading.marked(mm.group(1)):
                found.append((rule, r, it["line"] + 1, f"a Sources bullet is not a section citation: {mm.group(1)}"))
                continue
            cites.append((it["line"], mm.group(1)))
        if not cites:
            found.append((rule, r, start + 1, "a diagram's Sources list is empty"))
        if [c for _, c in cites] != sorted(c for _, c in cites):
            found.append((rule, r, cites[0][0] + 1, "a diagram's Sources list is not sorted"))
        for i, c in cites:
            path, target = source_text.resolve(c, r)
            if path not in known or target not in lineage[path]:
                continue  # the reference check already reports it
            if (path, target) == (r, dlin):
                found.append((rule, r, i + 1, "a diagram lists its own section as a source"))
                continue
            src = text_of[path].split("\n")
            sh, se = source_text.sections(text_of[path])[target]
            back = False
            own = source_text.strip_fences("\n".join(src[sh + 1:se])).split("\n")
            if record_types.type_of(reading.leaf(target), path):
                # a record section, or a record, refers to its diagrams in its Diagrams field only
                k = next((k for k, l in enumerate(own) if record_types.opens_key(l) and record_types.opens_key(l)["key"] == "Diagrams"), None)
                field = []
                if k is not None:
                    # the Diagrams field's list, read through the one reader of a block of fields
                    fields, _ = record_types.read_block(own, k, record_types.indent(own[k]), len(own))
                    field = (record_types.value_of(fields[0]) or "").split("\n") if fields else []
                own = field
            for l in own:
                for cm in record_checks.CITATION.finditer(l):
                    if source_text.resolve(cm.group(1), path) == (r, dlin):
                        back = True
            if not back:
                found.append((rule, r, i + 1, f"source does not refer to the diagram back: {c}"))


def layer_of(rel):
    for name, prefix in record_checks.LAYER.items():
        if rel.startswith(prefix):
            return name
    if rel in (record_checks.SPECS_AGENTS, record_checks.SPECS_ARCHITECTURE):
        return "agents"
    return "project" if rel == "AGENTS.md" else None


# @canon-spec: specs/methodology/sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed
def direction(src_layer, path, rel, line, found, section=True):
    """A reference never points down a layer except from the agents layer: the specs' entry point and
    their architecture file; application and methodology never refer to each other in either direction, but for a Construct
    field citing its construct's definition, which the caller leaves out; an application spec never refers to the agents
    layer; and no spec refers to a section of the project's root instructions, though a plain mention of them is no
    reference to their content. Shared by both forms."""
    dst_layer = layer_of(path)
    if not (src_layer and dst_layer and src_layer != dst_layer):
        return
    specs = ("methodology", "product", "technical")
    bad = (
        (src_layer == "methodology" and dst_layer in ("product", "technical"))
        or (src_layer in ("product", "technical") and dst_layer in ("methodology", "agents"))
        or (src_layer == "product" and dst_layer == "technical")
        or (section and src_layer in specs and dst_layer == "project")
    )
    if bad:
        found.append(("sourcing-and-citation/which-references-are-allowed.md § Which References Are Allowed",
                      rel, line, f"{src_layer} refers to {dst_layer}: {path}"))


# @canon-spec: specs/methodology/sourcing-and-citation/external-reference.md § External Reference § A Mapping onto a Standard
def mapping_rule_findings(scope):
    """The script's copy of the kinds of a departure's reason, held to the mapping's Departs For row; and each sentence
    of a methodology file naming a departure from a registered standard, in running text or in a table's cell, cites
    its mapping's row. The overview, the indexes and a mapping's own table are left aside."""
    root = scope.root
    out = []
    # the copy is held to the file it copies where the scope holds that file, as the construct checks' copies are
    sc = "specs/methodology/sourcing-and-citation/external-reference.md"
    row = next((l for l in scope.text_of.get(sc, "").split("\n") if l.startswith("| Departs For |")), "")
    if sc in scope.known and tuple(re.findall(r"`([^`]+)`", row)[:3]) != record_checks.DEPARTS_FOR:
        out.append((record_checks.MAPPING, sc, 0, f"the script's kinds of a departure's reason are not the Departs For row's: {list(record_checks.DEPARTS_FOR)}"))
    if not (root / record_checks.REGISTER).exists():
        out.append((record_checks.MAPPING, record_checks.REGISTER, 0, "no register of external standards, so no departure from one is checked"))
    alt = "|".join(re.escape(n) for n in sorted(scope.standards | {"FEEL"}, key=len, reverse=True))
    named = re.compile(r"\b(?i:(?:depart(?:s|ed|ing|ures?)?|differ(?:s|ed|ing|ences?)?|deviat(?:es?|ed|ing|ions?)) from|unlike|contrary to) (?P<n>" + alt + r")\b")
    for path in project_files.methodology_files(root):
        rel = path.relative_to(root).as_posix()
        if rel == "specs/methodology/architecture.md":
            continue
        lines, mapping = source_text.strip_fences(source_text.read(path)).split("\n"), False
        for n, line in enumerate(lines, 1):
            if line.startswith("|"):
                if n == 1 or not lines[n - 2].startswith("|"):
                    mapping = record_checks.is_mapping(constructs.cells(line), scope.standards)
                if mapping:
                    continue
            after = next((l for l in lines[n:] if l.strip()), "")
            f = record_types.opens_key(after)
            opens = re.match(r"(.+) Elements$", (f["value"] or "").strip()) if f and f["key"] == "Table Name" else None
            texts = constructs.cells(line) if line.startswith("|") else [line]
            for sentence in (s for text in texts for s in re.split(r"(?<=\.)\s+(?=[A-Z`])", text)):
                # a sentence opening a mapping, ending at a colon before the mapping's table, names no departure of its own
                for m in named.finditer(sentence):
                    std = "DMN" if m["n"] == "FEEL" else m["n"]
                    if sentence.rstrip().endswith(":") and opens and opens.group(1) == std:
                        continue
                    if f"{std} Elements." not in sentence:
                        out.append((record_checks.MAPPING, rel, n, f"a departure from {std} named in prose, citing no row of its mapping: {sentence[:90]}"))
    return out
