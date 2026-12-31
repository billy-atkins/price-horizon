"""Receipt paths for design documents."""

from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _values_of as design_values_of
from . import _workspace as design_workspace
import record_types
import re


def receipt_paths(text):
    fields = dict(design_forms.opening_fields(design_forms.header_text(text)))
    name, version = fields.get("Name", ""), fields.get("Version", "")
    if re.fullmatch(r"[a-z0-9-]+", name) and re.fullmatch(r"\d+\.\d+\.\d+", version):
        for skill in ("design-specs", "implement-specs"):
            yield design_workspace.repo_root() / ".ai/tmp" / skill / name / "research" / (version + ".json")


# @canon-spec: specs/methodology/working-files/design-document/assessed-area.md § Assessed Area § Research Carried Forward § Question Link
def question_links(body):
    return [{key: str(record_types.value_of(field)).strip() for key, field in design_values_of.values_of(item).items()}
            for item in design_field_of.records_read(body, "Links") or []]
