"""The tree of scopes the skills' shared code reads from the canon beside it, the one reader every script places a file
through: its scopes in the table's order, each with its parent; its leaves; and a file the tree places, a file serving
several sub-scopes by the table placing it. The tree is
read here from the canon itself, so these tests hold the shared code to it as it stands."""
import pytest

from audit_set import entry_script, project_files, spec_text

ROOT = spec_text.own_files()
# This module checks the tracked inventory and walks Python sources beyond its own skill.
REPOSITORY_INPUTS = ("tracked paths", "skill scripts", "test placement")


@pytest.fixture(scope="module")
def tree():
    return spec_text.scope_tree(ROOT)


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def test_the_tree_reads_the_scopes_the_script_holds_and_places_with_no_problem(tree):
    assert [(s, tree.parent.get(s)) for s in tree.names] == list(spec_text.SCOPES) and tree.problems == []


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def test_the_leaves_are_the_scopes_no_scope_lies_beneath(tree):
    assert tree.leaves() == ["core-canon", "skills", "application-specs", "code", "documentation", "working-files", "other"]


@pytest.fixture(scope="module")
def tracked_files():
    """-> every file the project tracks, or, in a project without version control, each it would track: the files these
    tests hold the scripts' placing to."""
    tracked = spec_text.tracked(ROOT)
    return sorted(project_files.project_paths(ROOT)[0] if tracked is None else tracked)


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def test_the_audits_sub_scope_filter_places_every_tracked_file_as_the_tree_places_it_for_a_run(tree, tracked_files):
    given = {s: entry_script().in_sub_scopes(ROOT, [s]) for s in spec_text.run_sub_scopes()}
    assert [(p, s) for p in tracked_files for s, lies_in in given.items()
            if lies_in(p) != (s in tree.sub_scopes_of(p))] == []


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def test_every_tracked_file_a_scope_names_lies_in_a_sub_scope_for_a_run_and_under_each_scope_a_design_declares(tree, tracked_files):
    declared = ["canon-specs", "application-specs", "code", "documentation", "other"]
    assert [p for p in tracked_files if tree.scope_naming(p) and not tree.sub_scopes_of(p)] == []
    assert [(p, s) for p in tracked_files for s in declared
            if not tree.sub_scopes_of(p, s) or not set(tree.sub_scopes_of(p, s)) <= set(tree.leaves())] == []


# @canon-spec: specs/methodology/working-files/kinds-of-working-file.md § Kinds of Working File
def test_the_shared_codes_copy_of_the_working_files_places_every_tracked_file_as_the_tree_does(tree, tracked_files):
    assert [p for p in tracked_files if spec_text.is_working_file(p) != tree.is_working_file(p)] == []


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def test_no_script_tests_a_file_against_a_path_the_tree_names_on_a_sub_scope(tree):
    """A test of whether a path starts with a path the tree names on a sub-scope places a file in that sub-scope, so
    each script asks the tree, or reads the sub-scope's folder from it, and writes no such path in its code."""
    import ast
    named = {p.rstrip("/") for s in tree.leaves() for p in tree.paths(s)}
    held = []
    for script in sorted(p for name in spec_text.skill_dirs(ROOT) for p in (ROOT / ".ai/skills" / name).rglob("*.py")):
        for node in ast.walk(ast.parse(script.read_text(encoding="utf-8"))):
            if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "startswith"
                    and node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)
                    and node.args[0].value.rstrip("/") in named):
                held.append("%s:%d %s" % (script.relative_to(ROOT).as_posix(), node.lineno, node.args[0].value))
    assert held == []


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.parametrize("scope, folder", [("core-canon", "specs/methodology/"), ("application-specs", "specs/application/")])
def test_a_sub_scopes_folder_is_read_from_the_tree(scope, folder):
    assert spec_text.scope_folder(scope) == folder


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.parametrize("path, named, sub_scopes", [
    ("specs/methodology/checks.md", "core-canon", ["core-canon"]),
    (".ai/skills/lib/spec-of-record/spec_text/__init__.py", "skills", ["skills"]),
    ("README.md", "documentation", ["documentation"]),
    ("AGENTS.md", "other", ["other"]),
    (".ai/follow-ups.md", "working-files", ["working-files"]),
    # a file no scope names lies in no sub-scope of a run
    ("notes/harbor.txt", None, []),
])
def test_a_file_a_leaf_names_lies_in_that_leaf(tree, path, named, sub_scopes):
    assert tree.scope_naming(path) == named and tree.sub_scopes_of(path) == sub_scopes


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
@pytest.mark.parametrize("design_scope, sub_scopes", [
    ("canon-specs", ["core-canon"]),
    ("application-specs", ["application-specs"]),
    ("documentation", ["core-canon"]),
    # for a run, an overview serves both kinds of specs
    (None, ["core-canon", "application-specs"]),
])
def test_an_overview_of_the_specs_serves_the_sub_scopes_the_table_places_it_in(tree, design_scope, sub_scopes):
    assert tree.sub_scopes_of("specs/index.md", design_scope) == sub_scopes


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def test_a_file_outside_the_scope_lies_in_other_for_a_designs_change(tree):
    assert tree.sub_scopes_of("notes/harbor.txt", "canon-specs") == ["other"]


# @canon-spec: specs/methodology/scope/what-spec-of-record-governs.md § What Spec of Record Governs
def test_a_reader_naming_the_fixture_files_reads_a_fixture_file_alone(tree):
    assert tree.read_by("tests/spec-of-record/fixtures/index.md") == {"fixture-files"}


@pytest.mark.parametrize("suite", ["audit-specs", "design-script"])
def test_a_set_reading_every_record_type_names_each_canon_file_declaring_one(suite):
    import ast
    import design_documents
    declaring = {spec["home"].split(" § ")[0] for spec in design_documents.report_types().values()}
    source = (ROOT / spec_text.TESTS / "scripts" / suite / "conftest.py").read_text(encoding="utf-8")
    named = next(ast.literal_eval(node.value) for node in ast.parse(source).body
                 if isinstance(node, ast.Assign) and node.targets[0].id == "FORM_FILES")
    assert declaring and sorted(declaring - set(named)) == []


def test_shared_packages_keep_implementation_modules_private():
    library = ROOT / ".ai/skills/lib/spec-of-record"
    for path in library.glob("*/*.py"):
        if path.name not in ("__init__.py", "__main__.py"):
            assert path.name.startswith("_") and not path.name.startswith("__"), path


def test_skills_import_only_public_package_members():
    import ast

    skills = ROOT / ".ai/skills"
    library = skills / "lib/spec-of-record"
    packages = {p.parent.name for p in library.glob("*/__init__.py")}
    for path in [*library.rglob("*.py"), *skills.glob("*/scripts/*.py")]:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                for item in node.names:
                    assert "." not in item.name or item.name.split(".")[0] not in packages, (path, item.name)
            elif isinstance(node, ast.ImportFrom) and not node.level:
                if node.module.split(".")[0] in packages:
                    assert node.module in packages and all(not i.name.startswith("_") for i in node.names), path


def test_shared_modules_have_one_way_dependencies():
    from graphlib import TopologicalSorter
    from library_inputs import dependencies

    library = ROOT / ".ai/skills/lib/spec-of-record"
    files = {p.relative_to(library).as_posix(): p for p in library.rglob("*.py")}
    modules = TopologicalSorter()
    for name, file in files.items():
        source = file.read_text(encoding="utf-8")
        # Include every initializer and private provider reached by an import.
        modules.add(name, *(files.keys() & dependencies(library, name, source, "", files=files)))
    assert set(modules.static_order()) == set(files)


def test_shared_packages_have_one_way_dependencies():
    """Two packages can depend on one another through disjoint provider files."""
    import ast
    from graphlib import TopologicalSorter

    library = ROOT / ".ai/skills/lib/spec-of-record"
    files = {p.relative_to(library).as_posix(): p for p in library.rglob("*.py")}
    roots = {name.partition("/")[0].removesuffix(".py") for name in files}
    packages = TopologicalSorter()
    for name, file in files.items():
        source = file.read_text(encoding="utf-8")
        owner = name.partition("/")[0].removesuffix(".py")
        imported = set()
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.Import):
                imported.update(item.name.partition(".")[0] for item in node.names)
            elif isinstance(node, ast.ImportFrom) and not node.level:
                imported.add(node.module.partition(".")[0])
        packages.add(owner, *(roots & imported))
    assert set(packages.static_order()) == roots


@pytest.mark.parametrize("path, owned", [
    (".ai/skills/lib/spec-of-record/reading.py", True),
    (".ai/skills/lib/reading.py", False),
])
def test_only_the_owned_library_belongs_to_skills(tree, path, owned):
    assert ("skills" in tree.sub_scopes_of(path)) == owned


def test_skill_directories_include_only_the_owned_library_once():
    directories = spec_text.skill_dirs(ROOT)
    assert directories.count("lib/spec-of-record") == 1
    assert "lib" not in directories
