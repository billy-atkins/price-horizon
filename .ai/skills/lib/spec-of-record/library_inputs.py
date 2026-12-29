"""Resolve the local Python files relevant to a skill or one of its tests."""

import ast
from functools import lru_cache
from pathlib import PurePosixPath

DIRECTORY = "lib/spec-of-record"
LEGACY_CODE = ".ai/skills/lib/"
SHARED_CODE = ".ai/skills/" + DIRECTORY + "/"


@lru_cache(maxsize=1024)
def imports(source):
    """Keep import syntax independent of the checkout and the importing package."""
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return ()
    result = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            result.extend((0, item.name, ()) for item in node.names)
        elif isinstance(node, ast.ImportFrom):
            result.append((node.level, node.module or "", tuple(i.name for i in node.names if i.name != "*")))
    return tuple(result)


def dependencies(root, name, source, shared=SHARED_CODE, *, files=None):
    """Include package initializers and missing candidates that could change resolution."""
    beside = PurePosixPath(name).parent
    library = PurePosixPath(shared)
    owned = beside.is_relative_to(library)
    depth = len((beside.relative_to(library) if owned else beside).parts)
    reached = set()

    def present(path):
        return str(path) in files if files is not None else (root / path).is_file()

    def directory(path):
        if files is None:
            return (root / path).is_dir()
        # A namespace in a prior inventory can have disappeared from the working tree.
        prefix = str(path) + "/"
        return any(name.startswith(prefix) for name in files)

    def resolve(folders, dotted):
        """Search each component in order. Namespace portions combine only if no regular package or module wins."""
        for part in dotted.split(".") if dotted else ():
            portions = []
            for folder in folders:
                package = folder / part
                init = package / "__init__.py"
                reached.add(str(init))
                if present(init):
                    portions = [package]
                    break
                module = package.with_suffix(".py")
                reached.add(str(module))
                if present(module):
                    return []
                if directory(package):
                    portions.append(package)
            if not portions:
                return []
            folders = portions
        return folders

    for level, module, members in imports(source):
        if level:
            if level > depth:
                continue
            base = beside
            for _ in range(level - 1):
                base = base.parent
            roots = [base]
        elif owned:
            roots = [library]
        elif beside.name == "scripts" and beside.parent.parent == library.parent.parent:
            # Skill entry scripts put the shared library at the front of sys.path.
            roots = [library, beside]
        else:
            roots = [beside, library]
        packages = resolve(roots, module)
        if packages:
            for member in members:
                resolve(packages, member)
    return reached
