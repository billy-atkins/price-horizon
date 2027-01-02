"""In application specs for constructs."""

import project_scope
import source_text

# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def in_application_specs(r):
    """-> whether a file lies in the application specs' folder, as the tree of scopes names it."""
    return r.startswith(project_scope.scope_folder(source_text.APPLICATION_SPECS))
