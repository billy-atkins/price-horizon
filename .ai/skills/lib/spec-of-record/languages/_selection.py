"""Selection for languages."""

import project_scope
from . import _paths as languages_paths
from . import _preferences as languages_preferences
import runtime


def selected(root):
    roots = project_scope.code_roots(root)
    paths = (languages_paths.application_paths(root, (rel for _, rel in project_scope.code_files(root, *roots)))
             if roots else languages_paths.project_paths(root))
    return ({v for path in paths if (v := project_scope.variant(path))} | languages_preferences.manual(root)
            | set(project_scope.stack_languages(root)))


def pack():
    import tree_sitter_language_pack as provider
    return provider.pack_with_config(provider.PackConfig(cache_dir=str(runtime.home() / "grammars")))
