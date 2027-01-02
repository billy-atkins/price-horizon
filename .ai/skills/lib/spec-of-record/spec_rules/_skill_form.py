"""Skill form for spec checks."""

import project_files
import project_scope
import record_checks
import source_text
import library_inputs
import record_types
from . import _coverage as checks_coverage
import re
import reading


# @canon-spec: specs/methodology/rule-checks/form-templates.md § Form Templates § Script Checks [Name: form-template-in-its-form]
def form_template_findings(scope):
    """Each form template, the core canon's and the skills', a file whose name ends
    `-form-template`, cites in its first placeholder a section holding a table of its form's parts; each heading it lays
    out, outside a fence, is a part's heading that table gives, in the table's order, one of a level the table gives
    none of being named in the section's words; where the table gives fields, each field under the title is one of them,
    in that order; and each field it lays out with a placeholder citing a record type's section is a field that type
    declares, in the type's order, a record's first field opening the next record."""
    def level(part):
        return len(part) - len(part.lstrip("#"))

    root = scope.root
    homes = {spec["home"]: spec for spec in record_types.TYPES.values()}
    out = []
    for f in project_files.md_files(root):
        rel = f.relative_to(root).as_posix()
        if not record_types.is_form_template(f.name):
            continue
        body = source_text.read(f)
        first = checks_coverage.PLACEHOLDER.search(body)
        cite = checks_coverage.PLACEHOLDER_CITE.search(first.group(0)) if first else None
        if not cite:
            out.append((checks_coverage.FORM_TEMPLATE_RULE, rel, 1, "a form template whose first placeholder cites no section stating its form"))
            continue
        form = checks_coverage._form_parts(root, cite.group(1), cite.group(2).strip())
        if form is None:
            out.append((checks_coverage.FORM_TEMPLATE_RULE, rel, body[:first.start()].count("\n") + 1,
                        f"a form template citing a section that holds no table of its form's parts: {cite.group(1)} § {cite.group(2).strip()}"))
        parts, words = form or ([], "")
        levels = {level(p) for p in parts}
        lines, at, under_title = body.split("\n"), -1, True
        order = {}
        stands = reading.lines(body)
        for i, line in enumerate(lines):
            if stands[i].fenced:
                continue
            laid = None
            if stands[i].kind == reading.HEADING and checks_coverage.TEMPLATE_HEADING.match(line):
                laid, what = line.strip(), "heading"
                under_title = under_title and level(laid) == 1
            elif under_title and 0 in levels and line.startswith("**") and (field := checks_coverage.TEMPLATE_FIELD.match(line)):
                laid, what = f"**{field.group(1).strip()}:**", "field"
            if form and laid:
                if laid in parts:
                    if parts.index(laid) <= at:
                        out.append((checks_coverage.FORM_TEMPLATE_RULE, rel, i + 1, f"a {what} out of its form's order: {laid}"))
                    else:
                        at = parts.index(laid)
                elif level(laid) in levels or laid.lstrip("# ") not in words:
                    out.append((checks_coverage.FORM_TEMPLATE_RULE, rel, i + 1, f"a {what} no part of its form gives: {laid}"))
            m = checks_coverage.TEMPLATE_FIELD.match(line)
            if not m:
                continue
            key = m.group(1).strip()
            for path, lineage in checks_coverage.PLACEHOLDER_CITE.findall(m.group(2)):
                spec = homes.get(f"{path} § {lineage.strip()}")
                if not spec:
                    continue
                declared = list(spec["fields"]) + [k for k in spec["section_fields"] if k not in spec["fields"]]
                if key not in declared:
                    out.append((checks_coverage.FORM_TEMPLATE_RULE, rel, i + 1, f"a field its record type does not declare: {key}"))
                    continue
                k = declared.index(key)
                if k and order.get(spec["home"], -1) > k:
                    out.append((checks_coverage.FORM_TEMPLATE_RULE, rel, i + 1, f"a field out of its record type's order: {key}"))
                order[spec["home"]] = k
    return out


# @canon-spec: specs/methodology/rule-checks/authoring-a-skill.md § Authoring a Skill § Script Checks [Name: script-check-carried-out]
def script_check_carried_out_findings(scope):
    """Each Script Check record standing in the specs, a record in a fenced block aside, cited by a canon-spec
    annotation in the scripts of a skill its Carried Out By names, or in the code the skills share."""
    root = scope.root
    cited = {}
    for name, _, _, line in checks_coverage.canon_spec_annotations(root):
        m = checks_coverage.CANON_SPEC_FORM.match(line)
        if m and name != record_checks.TESTS_CODE:
            cited.setdefault(m.group(1), set()).add(name)
    out = []
    for f in project_files.md_files(root):
        rel = f.relative_to(root).as_posix()
        if not rel.startswith("specs/") or record_types.is_form_template(rel):
            continue
        body = source_text.read(f)
        for lineage, (h, _) in source_text.sections(body).items():
            spec = record_types.type_of(reading.leaf(lineage), rel)
            if not spec or spec["home"] != record_checks.SCRIPT_CHECK_HOME:
                continue
            records, _ = record_types.parse_records(body, lineage, spec["section_fields"])
            for rec in records:
                values = dict((k, v) for k, v, _ in rec)
                named = str(values.get("Name", "")).strip()
                skills = set(re.findall(r"`\.ai/skills/([^`/]+)/`", str(values.get("Carried Out By", ""))))
                if not cited.get(f"{rel} § {lineage} [Name: {named}]", set()) & (skills | {library_inputs.DIRECTORY}):
                    line = next((ln for k, _, ln in rec if k == "Name"), h) + 1
                    out.append((checks_coverage.SCRIPT_CHECK_CARRIED_OUT, rel, line, f"a script check no canon-spec annotation cites in the scripts of a skill carrying it out, or in the code the skills share: {named}"))
    return out


# @canon-spec: specs/methodology/skills/registered-skills.md § Registered Skills
def registry_findings(scope):
    """The skills registry: it names each skill it registers, and each registered skill has its skill file; a missing
    or empty registry is a finding, never an empty scope."""
    names, found = project_scope.registry(scope.root)
    return found + [(project_scope.REGISTRY_RULE, project_scope.REGISTRY, 0, f"the registered skill {n} has no SKILL.md")
                    for n in names if not (scope.root / ".ai/skills" / n / "SKILL.md").exists()]


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def scope_findings(scope):
    """The scopes of the Scopes records, each with its parent, are the ones the script holds, and so are the working
    files the table of working files names, the working-files scope's paths, so a difference is reported for the
    user to review; and each home a scope names exists."""
    root = scope.root
    found = []
    held_files = root / record_checks.WORKING_FILES
    named = project_scope.working_files_table(source_text.read(held_files)) if held_files.exists() else None
    # a home holding no such table is ignored_findings' to report
    if named is not None and named != list(project_scope.WORKING_FILE_PATHS):
        found.append((record_checks.WORKING_FILES_RULE, record_checks.WORKING_FILES, 0, f"the working files are {named}, not the ones the script "
                                                            f"reads, {list(project_scope.WORKING_FILE_PATHS)}"))
    scope = root / record_checks.SCOPE_TREE
    if not scope.exists():
        return found
    scopes = project_scope.scope_records(source_text.read(scope))
    if scopes is None:
        return found + [(source_text.SCOPE_HOME, record_checks.SCOPE_TREE, 0, "the section holds no section titled Scopes")]
    held = [(s, p) for s, p, _ in scopes]
    if held != list(source_text.SCOPES):
        found.append((source_text.SCOPE_HOME, record_checks.SCOPE_TREE, 0, f"the scopes, each with its parent, are {held}, not the ones the script "
                                                 f"reads, {list(source_text.SCOPES)}"))
    for name, _, named in scopes:
        for home in re.findall(r'`([^`]+)`', named):
            path = reading.titles(home)[0].strip()
            if path.endswith((".md", "/")) and not (root / path.rstrip("/")).exists():
                found.append((source_text.SCOPE_HOME, record_checks.SCOPE_TREE, 0, f"the scope {name} names {path}, which does not exist"))
    return found


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § The Shape of the Scope
def scope_tree_findings(scope):
    """The scope's tree names exactly the methodology's files and folders, each folder alone, and every path it names
    exists."""
    root = scope.root
    if not (root / record_checks.SCOPE_TREE).exists():
        return []
    text = source_text.read(root / record_checks.SCOPE_TREE)
    found = []
    shape = reading.sections(text).get(("The Shape of the Scope",))
    tree = next((b.content + "\n" for b in reading.blocks(text) if shape and shape.line < b.opens and b.closed and not b.info), None)
    rule = "scope/what-spec-of-record-governs.md § The Shape of the Scope"
    if tree is None:
        return [(rule, record_checks.SCOPE_TREE, 0, "the scope's tree is missing")]
    stack, listed = [], set()
    methodology = project_scope.scope_folder(source_text.CORE_CANON)
    for line in tree.split("\n"):
        m = re.match(r'^([│ ├└─]*)(\S+)', line)
        if not m or not m.group(2).strip("…"):
            continue
        depth, name = len(m.group(1)) // 4, m.group(2)
        stack = stack[:depth] + [name]
        path = "".join(s if s.endswith("/") else s + "/" for s in stack[:-1]) + name
        if "<" in path:
            continue
        full = path
        if not (root / full.rstrip("/")).exists():
            found.append((rule, record_checks.SCOPE_TREE, 0, f"the tree names {full}, which does not exist"))
        inner = full[len(methodology):].rstrip("/") if full.startswith(methodology) else ""
        if inner and "/" not in inner:
            listed.add(name)
        elif inner:
            found.append((rule, record_checks.SCOPE_TREE, 0, f"the tree draws {full}, inside a methodology folder its own index.md lists"))
    # the methodology's top level as its index names it, a folder by its name ending `/`, and the index itself
    idx = root / methodology / "index.md"
    actual = set(re.findall(r'^\|\s*`([^`]+)`', source_text.read(idx), re.M)) | {"index.md"} if idx.is_file() else set()
    for n in sorted(actual - listed):
        found.append((rule, record_checks.SCOPE_TREE, 0, f"the tree does not name specs/methodology/{n}"))
    for n in sorted(listed - actual):
        found.append((rule, record_checks.SCOPE_TREE, 0, f"the tree names specs/methodology/{n}, which is not there"))
    return found
AUTHORING_HOME, AUTHORING_SECTION = reading.titles(record_checks.AUTHORING)


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill
def front_matter_limits():
    """-> ({a front matter field: the most characters it may hold}, a finding for each field given no number), read
    from the canon beside the script's own code."""
    home = source_text.own_files() / AUTHORING_HOME
    header, rows = (record_checks.first_table(source_text.read(home), AUTHORING_SECTION, "Field") if home.is_file() else None) or ([], [])
    cells = {row[0].strip("`"): dict(zip(header, row)).get("Most Characters", "").replace(",", "") for row in rows}
    limits = {field: int(cell) for field, cell in cells.items() if cell.isdigit()}
    return limits, [(record_checks.AUTHORING, AUTHORING_HOME, 0, f"no Most Characters given for a skill's {field}, so its length goes unchecked")
                    for field in ("name", "description") if field not in limits]
