"""Values for record types."""

import reading
import modeling
import source_text


def read_fact(host, cite, name):
    """The fact a Reads item cites, in its file or another, as a
    Decision Table takes it, untyped where its record breaks the Fact's Checks -> (Type, Values, May Be Absent), or
    None where it cites none."""
    path, target = source_text.resolve(cite, host)
    text = modeling.DECLARATION_TEXTS.get(path)
    if text is None or target not in source_text.sections(text):
        return None
    body, secs = source_text.strip_fences(text), source_text.sections(text)
    for _, n, d in modeling.fact_records(body, {target: secs[target]}):
        if n == name:
            # its record judged with its file's Facts records, as its file's own check judges it
            return modeling.checked_facts(modeling.fact_records(body, secs)).get(n)
    return None


# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
def closed_set_findings(text_of, sections=source_text.sections, strip_fences=source_text.strip_fences):
    """A closed set's records sit in the one record section a Values
    cites, a fact's or a field's; another section of its type holding records where they may sit is reported, and so is
    a field whose Values cite the definition of the set's type, since a field naming a member cites the set's section."""
    out, homes = [], {}
    candidates = {r: body for r, body in text_of.items() if "**Records:**" in body}
    for r, body in candidates.items():
        if not modeling.read_for_records(r):
            continue
        for _, _, d in modeling.fact_records(strip_fences(body), sections(body)):
            if d.get("cited"):
                path, target = source_text.resolve(modeling.CITATION.findall(d["cited"])[0], r)
                homes[(path, target)] = reading.leaf(target)
    for spec in modeling.TYPES.values():
        for f, cell in spec["cited"].items():
            path, target = source_text.resolve(modeling.CITATION.findall(cell)[0], spec["origin"].get(f, spec["declared"][0]))
            homes[(path, target)] = reading.leaf(target)
    closed = set()
    for (path, target), title in homes.items():
        spec = modeling.type_of(title, path)
        if not spec:
            continue
        closed.add(title)
        for r, body in candidates.items():
            if not r.startswith(spec["reach"]):
                continue
            live = strip_fences(body).split("\n")
            for lineage, (h, end) in sections(body).items():
                if reading.leaf(lineage) == title and (r, lineage) != (path, target) and any(modeling.opens_key(l) and modeling.opens_key(l)["key"] == "Records" for l in live[h + 1:end]):
                    out.append((modeling.RECORD_FORM, r, h + 1, f"a second record section of the closed set {path} § {target}"))
    for p, spec in modeling.TYPES.items():
        for f, (held, _) in spec["holds"].items():
            if held in closed:
                out.append((modeling.RECORD_FORM, *spec["declared"], f"a field whose Values cite the definition of a type whose record section a Values cites, the set's home, where a field naming a member cites that section: {f}"))
    return out
