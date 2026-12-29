"""Revisions for audit run."""

from audit_evidence import DEPENDING, EARLIER, READERS, REPLACED, companion_kind, role_of
import hashlib

import design_evidence
import library_inputs
from pathlib import Path
import spec_text
import re


def moved_definitions(texts, base, removed, additions):
    """Match the longest unambiguous run of removed code in another file to a new definition."""
    found = {}
    for unit, (path, lines) in additions.items():
        matches = {}
        for n in sorted(lines):
            value = texts.lines(path)[n - 1].strip()
            for source, earlier, number in removed.get(value, ()):
                if source != path:
                    matches.setdefault((source, earlier, number - n), []).append(number)
        best, candidates = 0, set()
        for (source, earlier, _), numbers in matches.items():
            prior = texts.before[base, source]
            same_name = earlier.partition("::")[2] == unit.partition("::")[2]
            for first, last in design_evidence.ranges(numbers):
                size = last - first + 1
                body = [line.strip() for line in prior.lines(source)[first - 1:last]]
                if not any(line[0].isalnum() or line.startswith("_") for line in body):
                    continue
                if size == 1 and not same_name and (len(removed[body[0]]) != 1 or len(body[0].split()) < 2):
                    continue
                if size > best:
                    best, candidates = size, set()
                if size == best:
                    if same_name and earlier not in texts.units_of(source):
                        candidates.add((source, tuple(sorted(prior.units_of(source)[earlier][1]))))
                    else:
                        candidates.add((source, tuple(range(first, last + 1))))
        if len(candidates) == 1:
            source, numbers = candidates.pop()
            found[unit] = [source, list(numbers)]
    return found


def previous_library(texts, base):
    """Use the scope as written at the base, including a scope file deleted by the change."""
    home = spec_text.SCOPE_TREE_HOME
    prior = texts.before.get((base, home), texts)
    return spec_text.declared_library("\n".join(prior.lines(home) or [])) or library_inputs.SHARED_CODE


def script_path(path, prefix=library_inputs.SHARED_CODE):
    """A deleted definition belongs to the library its own revision governed."""
    if path.startswith(library_inputs.LEGACY_CODE):
        return Path(path).is_relative_to(prefix)
    return path.startswith((".ai/skills/", spec_text.TESTS + "/"))


def module_name(path):
    """Keep same-named children of different packages distinct."""
    if not Path(path).is_relative_to(library_inputs.SHARED_CODE):
        return Path(path).stem
    relative = path.removeprefix(library_inputs.SHARED_CODE)
    return relative.removesuffix(".py").removesuffix("/__init__").replace("/", ".")


def import_origin(path, node):
    """Resolve a relative import from the package that contains the importing file."""
    if not node.level:
        return node.module or ""
    parts = module_name(path).split(".")
    if not path.endswith("/__init__.py"):
        parts.pop()
    if node.level > 1:
        parts = parts[:1 - node.level]
    return ".".join(parts + ([node.module] if node.module else []))


class _Exports(dict):
    """Map exported names to changed definitions. Resolve module aliases only for observed receivers."""

    def __init__(self, links, modules):
        super().__init__()
        self.modules = set(modules)
        self.aliases = {}
        self.resolved = {}
        for (parent, member), bindings in links.items():
            source = f"{parent}.{member}" if parent else member
            for owner, local in bindings:
                if member != "*":
                    self.aliases.setdefault(f"{owner}.{local}", set()).add(source)
        for module in list(self.modules):
            while "." in module:
                module = module.rpartition(".")[0]
                self.modules.add(module)

    def origins(self, receiver):
        """Follow bindings back to their source. A repeated binding cannot extend a route."""
        if receiver not in self.resolved:
            seen = set()
            pending = [(receiver, frozenset())]
            while pending:
                name, followed = pending.pop()
                if name in seen:
                    continue
                seen.add(name)
                prefix = name
                while "." in prefix:
                    if prefix not in followed:
                        for origin in self.aliases.get(prefix, ()):
                            pending.append((origin + name[len(prefix):], followed | {prefix}))
                    prefix = prefix.rpartition(".")[0]
            self.resolved[receiver] = seen
        return self.resolved[receiver]


def script_exports(texts, base, scripts, changed):
    """Follow named imports across both inventories, including aliases re-exported by a bridge."""
    import ast
    links = {}
    prefix = previous_library(texts, base)
    deleted = {p for revision, p in texts.before if revision == base and p.endswith(".py") and p not in scripts
               and script_path(p, prefix) and texts.lines(p) is None}

    def declarations(node):
        # Control flow can guard an export. Imports inside functions and classes are local.
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            yield node
        elif not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            for child in ast.iter_child_nodes(node):
                if isinstance(child, (ast.stmt, ast.ExceptHandler, ast.match_case)):
                    yield from declarations(child)

    for path in scripts | deleted:
        for source in (texts, texts.before.get((base, path))):
            if not source or not source.lines(path):
                continue
            try:
                tree = ast.parse("\n".join(source.lines(path)))
            except SyntaxError:
                continue
            for node in declarations(tree):
                for item in node.names:
                    local = item.asname or item.name
                    if isinstance(node, ast.ImportFrom):
                        key = import_origin(path, node), item.name
                    elif item.asname:
                        parent, _, child = item.name.rpartition(".")
                        key = parent, child
                    else:
                        # Both import clock and import clock.hour expose clock in the importing module.
                        local = item.name.partition(".")[0]
                        key = "", local
                    links.setdefault(key, set()).add((module_name(path), local))
    pending = [(module_name(design_evidence.unit_file(unit)), name, unit)
               for name, units in changed.items() for unit in units]
    exports = _Exports(links, {module_name(path) for path in scripts | deleted} |
                       {module for module, _, _ in pending})
    while pending:
        origin, name, unit = pending.pop()
        targets = set(links.get((origin, name), ()))
        if not name.startswith("_"):
            targets.update((parent, name) for parent, _ in links.get((origin, "*"), ()))
        for module, alias in targets:
            units = exports.setdefault(alias, {}).setdefault(module, set())
            if unit not in units:
                units.add(unit)
                pending.append((module, alias, unit))
    return exports


def script_references(texts, path, changed, exports=None):
    """Resolve imports and aliases before following name matches. A bare call in a script belongs
    to its own module unless imported. Attribute calls through an unresolved receiver remain candidates."""
    import ast
    if exports is None:
        exports = _Exports({}, ())
    lines = texts.lines(path)
    _, structures, _, _ = texts.parse(path)
    refs = [(name, n) for kind, name, _, n in structures if kind == "references"]
    initializer = path.endswith("/__init__.py")
    if not any(name in changed or name in exports for name, _ in refs):
        if not any("from " in line or " as " in line for line in lines):
            return
    try:
        tree = ast.parse("\n".join(lines))
    except SyntaxError:
        # The search can read a newer Python grammar. Retain its possible references.
        for name, n in refs:
            if name in changed:
                yield n, changed[name]
        return
    modules, imported, stars = {}, {}, set()
    loaded = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)}
    shadowed = set()
    # Only rely on a library binding if it is unambiguous throughout the module.
    libraries = {item.asname or item.name: item.name for stmt in tree.body if isinstance(stmt, ast.Import)
                 for item in stmt.names if item.name in ("re", "hashlib")}
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load):
            shadowed.add(node.id)
        elif isinstance(node, ast.arg):
            shadowed.add(node.arg)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.ExceptHandler,
                               ast.MatchAs, ast.MatchStar)):
            shadowed.add(node.name)
        elif isinstance(node, ast.MatchMapping):
            shadowed.add(node.rest)
        elif isinstance(node, ast.Attribute) and not isinstance(node.ctx, ast.Load) and isinstance(node.value, ast.Name):
            libraries.pop(node.value.id, None)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for item in node.names:
                local = item.asname or item.name
                if local == "*":
                    libraries.clear()
                elif isinstance(node, ast.ImportFrom) or libraries.get(local) != item.name:
                    libraries.pop(local, None)
                if isinstance(node, ast.Import):
                    local = item.asname or item.name.split(".")[0]
                    modules.setdefault(local, set()).add(item.name if item.asname else local)
                else:
                    # Re-exports need not have the same file name as the local binding.
                    module = import_origin(path, node)
                    # A name from a plain module can be another module it re-exports.
                    # Only narrow the receiver when the imported child exists.
                    child = f"{module}.{item.name}"
                    prefix = library_inputs.SHARED_CODE + child.replace(".", "/")
                    if (not exports.modules.isdisjoint(exports.origins(child)) or texts.lines(prefix + ".py") is not None
                            or texts.lines(prefix + "/__init__.py") is not None):
                        modules.setdefault(local, set()).add(child)
                    origins = exports.origins(module)
                    if item.name == "*":
                        stars.update(origins)
                    else:
                        targets = {u for u in changed.get(item.name, ())
                                   if module_name(design_evidence.unit_file(u)) in origins}
                        for origin in origins:
                            targets.update(exports.get(item.name, {}).get(origin, ()))
                        imported.setdefault(local, set()).update(targets)
                        # A removed name breaks import even without a local use. Keep the use as the
                        # caller where one exists, and the public re-export in an initializer as well.
                        if targets and (initializer or local not in loaded):
                            yield item.lineno, targets
    for name in shadowed:
        libraries.pop(name, None)
        modules.pop(name, None)
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            targets = imported.get(node.id, set()) | {
                u for u in changed.get(node.id, ()) if design_evidence.unit_file(u) == path or module_name(design_evidence.unit_file(u)) in stars}
            for module in stars:
                targets.update(exports.get(node.id, {}).get(module, ()))
        elif isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Load):
            if node.attr not in changed and node.attr not in exports or library_result(node.value, libraries):
                continue
            receiver, suffix = node.value, ""
            while isinstance(receiver, ast.Attribute):
                suffix = "." + receiver.attr + suffix
                receiver = receiver.value
            possible = set()
            if isinstance(receiver, ast.Name):
                for module in modules.get(receiver.id, ()):
                    possible.update(exports.origins(module + suffix))
            targets = {u for u in changed.get(node.attr, ()) if not possible or module_name(design_evidence.unit_file(u)) in possible}
            for module, units in exports.get(node.attr, {}).items():
                if not possible or module in possible:
                    targets.update(units)
        else:
            continue
        if targets:
            yield node.lineno, targets


def earlier_fixtures(edits, texts=None):
    """Find fixture keys that could have lost a reader, without running the earlier tests.
    Resolve shared declarations, including unpacking and slicing. Unresolved keys keep the named
    file in scope. Only a genuinely unknown source can require all surviving fixtures."""
    import ast
    lost, modules, shared = set(), {}, {}

    def provider(path):
        parts = Path(path).with_suffix("").parts
        return parts[:-1] if parts[-1] == "__init__" else parts

    for path, ((old, removed), _) in edits.items():
        if not removed or not path.startswith(spec_text.TESTS + "/") or not path.endswith(".py"):
            continue
        try:
            module = ast.parse(old)
        except SyntaxError:
            return None
        modules[path] = module, removed
        for node in module.body:
            if isinstance(node, ast.Assign) and not removed.isdisjoint(range(node.lineno, node.end_lineno + 1)):
                for lhs in node.targets:
                    if isinstance(lhs, ast.Name):
                        shared.setdefault(provider(path), {})[lhs.id] = node.value

    if shared and texts:
        for path in texts.subjects:
            if path in modules or not path.startswith(spec_text.TESTS + "/") or not path.endswith(".py"):
                continue
            body = edits[path][0][0] if path in edits else "\n".join(texts.lines(path))
            if "import" not in body:
                continue
            try:
                modules[path] = ast.parse(body), set()
            except SyntaxError:
                return None

    def sources(path, level, name):
        # Relative imports have an exact package. Absolute names may start at a test suite's own root.
        parts = tuple(name.split(".")) if name else ()
        if level:
            yield shared.get(Path(path).parts[:-level] + parts, {})
            return
        for size in range(len(parts), 0, -1):
            matches = [values for owner, values in shared.items() if owner[-size:] == parts[-size:]]
            if matches:
                yield from matches
                return

    for path, (module, removed) in modules.items():
        bindings, affected = {}, set()

        def bind(local, value):
            # Where more than one suite could supply a binding, retain the unresolved reader.
            bindings[local] = None if local in affected else value
            affected.add(local)

        for node in module.body:
            if isinstance(node, ast.Assign):
                for lhs in node.targets:
                    if isinstance(lhs, ast.Name):
                        bindings[lhs.id] = node.value
                        if lhs.id in shared.get(provider(path), {}):
                            affected.add(lhs.id)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                for item in node.names:
                    local = item.asname or item.name
                    level, name = 0, item.name
                    if isinstance(node, ast.ImportFrom):
                        level = node.level
                        for values in sources(path, level, node.module or ""):
                            if item.name in values:
                                bind(local, values[item.name])
                        name = ".".join(filter(None, (node.module, item.name)))
                    for values in sources(path, level, name):
                        for key, value in values.items():
                            bind(local + "." + key, value)
        if not removed and not affected:
            continue

        def strings(node, seen=()):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                return [node.value]
            if isinstance(node, (ast.Name, ast.Attribute)):
                name = ast.unparse(node)
                if name in bindings and name not in seen:
                    return strings(bindings[name], (*seen, name))
            if isinstance(node, ast.Starred):
                return strings(node.value, seen)
            if isinstance(node, (ast.List, ast.Tuple)):
                return [s for part in node.elts for s in strings(part, seen)]
            if isinstance(node, ast.Dict):
                return [s for key in node.keys for s in strings(key, seen)]
            if isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Slice):
                bounds = [ast.literal_eval(x) if x else None for x in (node.slice.lower, node.slice.upper, node.slice.step)]
                return strings(node.value, seen)[slice(*bounds)]
            raise ValueError("unresolved fixture declaration")

        def changed(node):
            return not removed.isdisjoint(range(node.lineno, node.end_lineno + 1))

        def depends(node):
            return any(isinstance(n, (ast.Name, ast.Attribute)) and ast.unparse(n) in affected for n in ast.walk(node))

        while True:
            more = {key for key, value in bindings.items() if key not in affected and depends(value)}
            if not more:
                break
            affected.update(more)
        removed_marks = {call for fn in ast.walk(module) if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef))
                         and fn.lineno in removed for decorator in fn.decorator_list for call in ast.walk(decorator)
                         if isinstance(call, ast.Call)}
        for node in ast.walk(module):
            if isinstance(node, ast.Subscript) and getattr(node.value, "id", "") == "fixtures":
                if changed(node) or depends(node):
                    lost.update((None, x.value) for x in ast.walk(node.slice) if isinstance(x, ast.Constant))
            if not isinstance(node, ast.Call) or getattr(node.func, "attr", "") != "reads":
                continue
            if node not in removed_marks and not changed(node) and not depends(node):
                continue
            values = []
            try:
                for arg in node.args:
                    values.extend(strings(arg))
            except (ValueError, TypeError):
                if not values:
                    return None
                lost.add((values[0], None))
            else:
                lost.update((values[0], name) for name in values[1:])
    return lost


def readers_named(tests):
    """-> the tests reading a fixture as a share names them: each file of tests, then the names of its tests."""
    files = {}
    for test in tests:
        path, _, name = test.partition("::")
        files.setdefault(path, []).append(name)
    return "; ".join("`%s`: %s" % (path, ", ".join("`%s`" % n for n in names)) for path, names in files.items())


def holds_fixtures(path):
    """-> whether a file holds the tests' fixtures: a file of their folder other than its index."""
    return spec_text.durable_kind(path) == spec_text.FIXTURE and not path.endswith("/" + spec_text.FIXTURES_INDEX)

def partable(texts, side):
    """-> whether a pair's side is a file whole, named by its path, which a unit of it may stand for."""
    return bool(side) and texts.lines(side) is not None


def library_result(receiver, modules):
    """Recognize literal values and direct results of known library functions."""
    import ast
    if isinstance(receiver, (ast.Constant, ast.JoinedStr, ast.List, ast.Tuple, ast.Dict, ast.Set)):
        return True
    if not isinstance(receiver, ast.Call) or not isinstance(receiver.func, ast.Attribute):
        return False
    function = receiver.func
    if not isinstance(function.value, ast.Name):
        return False
    module = modules.get(function.value.id)
    if module == "hashlib":
        return function.attr == "new" or function.attr in hashlib.algorithms_guaranteed
    return module == "re" and function.attr in {"sub", "subn", "escape", "split", "findall", "compile"}
