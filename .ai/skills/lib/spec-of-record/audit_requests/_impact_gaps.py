"""Impact gaps for design documents."""

import design_evidence
import spec_text
import json


# @canon-spec: specs/methodology/rule-checks/check-evidence.md § Check Evidence § Script Checks [Name: audit-report-matches-assignment]
# @canon-spec: specs/methodology/working-files/check-evidence.md § Check Evidence § Check Inventory
def impact_gaps(root, inventory, comparisons, scope):
    """Reproduce the coverage claimed for each obligation, leaving the reason for its boundary to the reader.
    An earlier run retains its own revision and completed reading, never replayed on today's files."""
    import search
    impacts = inventory.get("impacts", {})
    if not isinstance(impacts, dict) or impacts.keys() != comparisons:
        return ["Impacts must account for exactly the assigned rule comparisons"]
    if not comparisons:
        return []
    ctx = {"root": root, "complete": True}
    full, sources = None, {}
    gaps = []
    for key, obligations in impacts.items():
        if not isinstance(obligations, list):
            gaps.append(key + ": expected a list of affected requirements")
            continue
        method = key[len("Rule comparison: "):].split(" / ", 1)[0]
        seen = set()
        for item in obligations:
            if not isinstance(item, dict) or set(item) != {"requirement", "searches", "examined"}:
                gaps.append(key + ": invalid impact record")
                continue
            rule, queries, examined = item["requirement"], item["searches"], item["examined"]
            if not isinstance(rule, str) or not rule.strip() or rule.strip() in seen:
                gaps.append(key + ": missing or repeated requirement")
                continue
            seen.add(rule.strip())
            if not isinstance(examined, list) or not all(isinstance(p, str) and p.strip() for p in examined) or len(set(examined)) != len(examined):
                gaps.append(key + ": invalid or repeated examination")
                continue
            try:
                if queries != "all" and (not isinstance(queries, list) or not queries):
                    raise ValueError("expected complete searches or all")
                if scope is None:
                    continue
                if queries == "all":
                    if full is None:
                        full = design_evidence.independent_readings(root, scope)
                    if method not in full:
                        raise ValueError("cannot establish the governed population")
                    due = full[method]
                else:
                    if method not in sources:
                        tree = spec_text.scope_tree(root)
                        reads = design_evidence.prescribed_readings(root, scope)[method]
                        files, _ = design_evidence.scoped_evidence_sources(root, scope)
                        sources[method] = {p for p in files if tree.read_by(p) & reads}
                    due = design_evidence.impact_matches(queries, sources[method], ctx)
                if set(examined) != due:
                    gaps.append(key + ": examinations differ from the required places for " + rule)
            except (ValueError, OSError, search.CannotSearch, search.MissingRequirements) as error:
                gaps.append(key + ": cannot verify impact: " + str(error))
    return gaps


# @canon-spec: specs/methodology/rule-checks/design-log-entry.md § Design Log Entry § Script Checks [Name: audits-run-or-bypassed]
# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § Agent Evaluations § Offline Eval Case
def eval_case_checks(root, scope):
    """Return the declared eval identities and their checks for the requested sub-scopes."""
    cases, gaps = {}, []
    folder = root / spec_text.TESTS / "evals"
    for source in sorted(folder.glob("*.json")):
        try:
            case = json.loads(source.read_text(encoding="utf-8"), object_pairs_hook=design_evidence.unique_evidence_fields)
        except (ValueError, OSError):
            case = None
        said = lambda value: isinstance(value, str) and bool(value.strip())
        if (not isinstance(case, dict) or not all(said(case.get(field)) for field in ("task", "criteria"))
                or not all(isinstance(case.get(field), list) and case[field] and all(map(said, case[field]))
                           for field in ("scope", "checks"))):
            gaps.append("invalid eval declaration: " + design_evidence.rel_to(source, root))
            continue
        if set(case["scope"]) - (set(spec_text.scope_tree(root).leaves()) - {"working-files"}):
            gaps.append("unknown scope in eval declaration: " + design_evidence.rel_to(source, root))
            continue
        if set(case["scope"]).intersection(scope):
            cases[source.stem] = set(case["checks"])
    return cases, gaps
