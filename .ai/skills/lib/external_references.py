"""Read workspace package release series from the methodology's external references."""
from functools import lru_cache
from importlib import metadata
from pathlib import Path
import re

from record_types import parse_records


REGISTER = Path(__file__).resolve().parents[3] / "specs/methodology/external-references.md"


@lru_cache(maxsize=1)
def _versions(text):
    records, problems = parse_records(text, "External References")
    if problems:
        raise ValueError(problems[0][2])
    versions = {}
    for record in records:
        fields = {key: value for key, value, _ in record}
        name = fields["Name"]
        if name in versions:
            raise ValueError(f"duplicate record for {name}")
        versions[name] = fields.get("Version")
    return versions


def required_version(name):
    try:
        series = _versions(REGISTER.read_text(encoding="utf-8"))[name]
        if not isinstance(series, str) or not re.fullmatch(r"[0-9]+\.[0-9]+", series):
            raise ValueError("expected a major.minor Version")
    except (OSError, ValueError, KeyError) as error:
        raise ValueError(f"{REGISTER}: cannot read required version for {name}: {error}") from error
    return series


def check_version(name, actual=None):
    series = required_version(name)
    if actual is None:
        actual = metadata.version(name)
    if not re.fullmatch(re.escape(series) + r"\.[0-9]+", actual):
        raise RuntimeError(f"found {name} {actual}, require {series}.x")
    return f"{actual} (required {series}.x)"


PACKAGES = ("fastembed", "numpy", "sqlite-vec", "tree-sitter", "tree-sitter-language-pack", "markdown-it-py", "uniseg", "pytest")


def mismatches(installed):
    """Compare a candidate's inventory with the checkout without importing its packages."""
    for name in ("Python", *PACKAGES):
        actual = installed.get(name)
        if not actual:
            yield f"absent {name}, require {required_version(name)}.x"
            continue
        try:
            check_version(name, actual)
        except RuntimeError as error:
            yield str(error)


def pip_requirement(name):
    return f"{name}=={required_version(name)}.*"
