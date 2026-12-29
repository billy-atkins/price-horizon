"""Temporary comparison inputs for packing the same reading checks two ways."""
from collections import defaultdict
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / ".ai/skills/lib"))
import audit_run
import spec_checks
from support import digest

# Matched inventory including the independently selectable release checks.
WORKLOAD = "4fb35c12fcf611cbcaef21b57237abcc631b80620a234d32607b5a953e0502fd"


def records(text, heading, key):
    table = spec_checks.first_table(text, heading, key, 3)
    if not table:
        raise ValueError(f"Missing table in {heading}")
    fields, rows = table
    result = {}
    for cells in rows:
        row = dict(zip(fields, cells, strict=True))
        name = row[key]
        if not name or name in result:
            raise ValueError(f"Missing or duplicate {key} in {heading}")
        result[name] = row
    return result


def comparison_inputs(text):
    """Prepare method and family packages of rule references for matched trials."""
    checks = records(text, "Classification of Reading Checks", "Check ID")
    families = records(text, "Semantic Families", "Semantic Family")
    selected = {}
    for key, row in checks.items():
        if row.get("Enabled") not in ("true", "false"):
            raise ValueError(f"Invalid Enabled value for {key}")
        if row["Enabled"] == "true":
            selected[key] = {k: v for k, v in row.items() if k not in ("Enabled", "Semantic Family")}

    fingerprint = digest(json.dumps(selected, sort_keys=True).encode())
    if fingerprint != WORKLOAD:
        raise ValueError("The selected workload differs from the matched check inventory")

    methods, groups = defaultdict(list), {}
    for key in sorted(selected):
        row = selected[key]
        if row["Requires"] and row["Requires"] not in selected:
            raise ValueError(f"Missing prerequisite for {key}")
        name = checks[key]["Semantic Family"]
        if not families.get(name, {}).get("Description"):
            raise ValueError(f"Undefined family for {key}")
        evidence = row["Class"].rsplit(".", 1)[0]
        package = groups.setdefault(name, {"evidence": evidence, "checks": []})
        if package["evidence"] != evidence:
            raise ValueError(f"Mixed evidence groups in {name}")
        package["checks"].append(key)
        methods[row["Audit"]].append(key)
    return {"workload": fingerprint, "checks": selected, "by_method": methods, "by_family": groups}


if __name__ == "__main__":
    source = (ROOT / audit_run.READING_UNITS).read_text(encoding="utf-8")
    print(json.dumps(comparison_inputs(source), indent=2, sort_keys=True))
