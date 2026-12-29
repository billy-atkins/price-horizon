"""Public operations for languages."""

from project_scope import ALIASES, CODE, IGNORED, TEST_DEFINITIONS, WHY, canonical, require, variant
from ._paths import (
    application_path, application_paths, candidates, ignore_rules, project_paths, provisional_source,
    under_git,
)
from ._preferences import change, manual, preference_path
from ._selection import pack, selected
