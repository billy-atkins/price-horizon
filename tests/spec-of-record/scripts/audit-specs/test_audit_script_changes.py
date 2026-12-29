"""Track changes to instructions, skills, callers and supporting code."""
import pytest
from audit_set import started
from audit_set import audit_run, project, spec_text
import design_documents
from audit_set import (
    CHECKS, CITED, CLOCK, CLOCK_CHANGE, CLOCK_CHANGE_READS, CLOCK_CODE, CLOCK_READS, CLOCK_USERS, GUIDE, HIGH,
    HOME, KEY, LOW, PAIRS, READS, REPORT, SKILL_FOLDER, SPRING, STYLE, TESTS, answer, changed_clock,
    committed, fixture_judgments, keep_satisfied, keys, tides,
)

ADDED, OWN = "AGENTS.md § Spec of Record", "AGENTS.md § The Harbor's Own"
INSTRUCTIONS = dict(PAIRS, **{"tide-agents-citing-the-style-twice": "AGENTS.md"})
INSTRUCTIONS_READS = ("audit-run.md", *INSTRUCTIONS)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*INSTRUCTIONS_READS)
def test_an_audit_reads_only_what_spec_of_record_added_to_the_root_instructions(work, fixtures):
    root = project(work, fixtures, INSTRUCTIONS)
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    # both sections cite the rule in the same words
    assert [(unit, place) for check, unit, place in run.data["judgments"].values() if check == HOME] == [(CITED, "AGENTS.md:9")]


@pytest.mark.reads(*INSTRUCTIONS_READS)
def test_a_place_saying_the_same_is_never_the_projects_own_part_of_the_root_instructions(work, fixtures):
    texts = audit_run.Texts(project(work, fixtures, INSTRUCTIONS))
    found = {name for pair in audit_run.same_saying(texts.root, texts, {STYLE + ":3"}) for name in pair}
    assert ADDED in found and OWN not in found


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*INSTRUCTIONS_READS)
@pytest.mark.reads("audit-run.md", "harbor-clock-instruction")
def test_a_change_to_the_projects_own_part_of_the_root_instructions_owes_no_judgment(work, fixtures):
    root = project(work, fixtures, INSTRUCTIONS)
    base = committed(root)
    project(work, fixtures, {"harbor-clock-instruction": "AGENTS.md"})
    run, shares = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    assert run.data["judgments"] == {} and shares == []


@pytest.mark.action("--pack-shares", "--join-answers")
@pytest.mark.passes
@pytest.mark.reads(*READS)
@pytest.mark.reads("audit-run.md", "harbor-flood-instruction", "tide-guide-neaps-changed")
@pytest.mark.reads("audit-reader-answers.md", "tide-answers-further-search")
def test_a_further_search_of_documentation_excludes_both_parts_of_root_instructions(work, fixtures):
    root = tides(work, fixtures, harbor_flood_instruction="AGENTS.md")
    base = committed(root)
    (root / GUIDE).write_text(fixtures["tide-guide-neaps-changed"], encoding="utf-8", newline="\n")
    run, (share,) = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), base)
    answer(root, share, fixtures["tide-answers-further-search"])
    run.join()
    # Both sections match, but this check only reads documentation.
    assert KEY + SPRING in run.data["judgments"]
    assert KEY + ADDED not in run.data["judgments"] and KEY + OWN not in run.data["judgments"]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*INSTRUCTIONS_READS)
@pytest.mark.reads("audit-run.md", "tide-notes-citing-the-instructions")
def test_a_passage_citing_the_root_instructions_is_read_with_the_added_part_alone(work, fixtures, monkeypatch):
    import search
    root = project(work, fixtures, dict(INSTRUCTIONS, **{"tide-notes-citing-the-instructions": "docs/notes.md"}))
    engine = type(search.search_of(root))
    given = engine.cited_sections

    def with_the_file_whole(self, *args):
        """The search reads the bare name on line 7 as no reference, so what it would give for one is added."""
        answer = given(self, *args)
        answer.places.append(next(str(p) for p in answer.places if " line 5 cites" in str(p)).replace(
            " line 5 ", " line 7 ").replace(ADDED, "AGENTS.md"))
        return answer
    monkeypatch.setattr(engine, "cited_sections", with_the_file_whole)
    run, _ = audit_run.start(root, REPORT, ["documentation"], depth="deep", all_options=True)
    read = {place: run.texts.text(unit) for check, unit, place in run.data["judgments"].values() if unit.startswith("AGENTS.md")}
    # the notes refer to the project's own section on line 3, the added one on line 5 and the file whole on line 7
    assert sorted(read) == ["docs/notes.md:5", "docs/notes.md:7"]
    assert all(text.startswith("## Spec of Record") and "The Harbor's Own" not in text for text in read.values())


@pytest.mark.reads(*INSTRUCTIONS_READS)
def test_a_check_reads_no_unit_and_no_passage_of_the_projects_own_part_of_the_root_instructions(work, fixtures):
    root = project(work, fixtures, INSTRUCTIONS)
    assert design_documents.instructions_reached(root, {"AGENTS.md", STYLE}) == {ADDED, STYLE}


@pytest.mark.reads(*INSTRUCTIONS_READS)
def test_qualified_instruction_passages_exclude_the_projects_own_part(work, fixtures):
    root = project(work, fixtures, INSTRUCTIONS)
    pair = " -> " + CITED
    assert design_documents.instructions_reached(root, {
        "AGENTS.md:5", "AGENTS.md:9", OWN, ADDED, "AGENTS.md:5" + pair, "AGENTS.md:9" + pair, OWN + pair}) == {
        "AGENTS.md:9", ADDED, "AGENTS.md:9" + pair}


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS)
def test_a_targeted_clock_change_reaches_surviving_callers_once_and_leaves_an_unrelated_clock_alone(work, fixtures):
    root, base = changed_clock(work, fixtures)
    texts = audit_run.Texts(root)
    listed = audit_run.judgments(root, texts, ["skills"], base)[0]
    subjects = [unit for check, unit, place in listed.values() if check == "Skill form" and not place]
    assert sorted(u for u in subjects if u.startswith(CLOCK_USERS)) == [
        CLOCK_USERS + "::light", CLOCK_USERS + "::read_tide", CLOCK_USERS + "::ring"]
    assert texts.callers[CLOCK_USERS + "::read_tide"] == [CLOCK_CODE + "::tide"]
    assert texts.callers[CLOCK_USERS + "::light"] == [CLOCK_CODE + "::lamp"]
    assert CLOCK_CODE + "::tide" in subjects
    assert not {CLOCK_CODE + "::" + name for name in ("sunrise", "bell", "lamp")} & set(subjects)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS)
@pytest.mark.parametrize("name, expected", [
    ("tide", ""), ("dock", "def dock(time):"), ("hour", None),
    ("reading", "value = time.hour"), ("chime", "def bell(time)")])
def test_a_change_comparison_gets_only_its_predecessor(work, fixtures, name, expected):
    root, base = changed_clock(work, fixtures)
    prior = audit_run.Texts(root).earlier(base, CLOCK_CODE + "::" + name, "alone")
    if expected is None:
        assert prior == fixtures["tide-clock-before"].split("\n\n")[0]
    elif expected:
        assert expected in prior
    else:
        assert prior == ""
    assert "return time.sunrise" not in prior


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "tide-clock-change-rule")
def test_a_reader_sees_an_addition_without_the_removed_body(work, fixtures):
    root, base = changed_clock(work, fixtures)
    project(work, fixtures, {"tide-clock-change-rule": audit_run.READING_UNITS})
    run, shares = audit_run.start(root, REPORT, ["skills"], base)
    caller = audit_run.key_of("Skill form", CLOCK_USERS + "::read_tide", None)
    question = audit_run.key_of("Skill form", CLOCK_CODE + "::tide", audit_run.REPLACED + base)
    assert caller in keys(shares) and question in keys(shares)
    assert audit_run.key_of("Skill form", CLOCK_USERS + "::read_tide", audit_run.REPLACED + base) not in keys(shares)
    removed = fixtures["tide-clock-before"].splitlines().index("def lamp(time):") + 1
    assert all(not (first <= removed <= last) for s in shares
               for first, last in s["ranges"]["earlier"].get(base + ":" + CLOCK_CODE, []))
    (share, jid), = [(s, j) for s in shares for j, (k, _) in s["judgments"].items() if k == question]
    assert any(line.startswith(jid + ":") and "no earlier lines" in line
               for line in (root / share["share"]).read_text(encoding="utf-8").splitlines())


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: shares-cover-owed-questions]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "tide-clock-change-rule")
def test_a_moved_definition_keeps_its_earlier_path_and_text_in_a_reconstructed_share(work, fixtures):
    root = project(work, fixtures, CLOCK_CHANGE)
    base = committed(root)
    moved = ".ai/skills/lib/spec-of-record/quay.py"
    (root / CLOCK_CODE).unlink()
    project(work, fixtures, {"tide-clock-after": moved, "tide-clock-change-rule": audit_run.READING_UNITS})
    run, shares = audit_run.start(root, REPORT, ["skills"], base)
    unit = moved + "::dock"
    assert run.data["predecessors"][unit][0] == CLOCK_CODE
    key = audit_run.key_of("Skill form", unit, audit_run.REPLACED + base)
    share, = [s for s in shares if key in keys([s])]
    shown = "\n".join(audit_run.share_pieces(root, share["share"]))
    assert "earlier file `" + CLOCK_CODE + "`" in shown and "def dock(time):" in shown


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "tide-clock-change-rule")
def test_a_reopened_caller_keeps_its_context_until_the_clock_changes(work, fixtures):
    root, base = changed_clock(work, fixtures)
    project(work, fixtures, {"tide-clock-change-rule": audit_run.READING_UNITS})
    run, shares = audit_run.start(root, REPORT, ["skills"], base)
    caller = audit_run.key_of("Skill form", CLOCK_USERS + "::read_tide", None)
    reopened = audit_run.Run(root, root / REPORT)
    assert reopened.fp(caller) == run.fp(caller)
    (root / CLOCK_CODE).write_text(fixtures["tide-clock-before"], encoding="utf-8", newline="\n")
    assert audit_run.Run(root, root / REPORT).fp(caller) != run.fp(caller)


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS, "tide-clock-shared-reads")
def test_a_removed_test_with_a_shared_declaration_reaches_only_the_fixtures_it_read(work, fixtures):
    root = project(work, fixtures, dict(CLOCK, **{"tide-clock-shared-reads": TESTS}))
    base = committed(root)
    (root / TESTS).write_text("", encoding="utf-8")
    assert fixture_judgments(root, base, set()) == [(HIGH, "")]


@pytest.mark.reads("audit-run.md", "tide-clock-citing-the-style")
@pytest.mark.parametrize("line, span", [
    pytest.param(1, "1-21", id="the-module"), pytest.param(6, "6-8", id="a-statement"),
    pytest.param(12, "12-14", id="a-function"), pytest.param(18, "18-21", id="a-method")])
def test_a_line_of_code_citing_a_section_is_read_as_the_unit_its_annotation_covers(work, fixtures, line, span):
    texts = audit_run.Texts(project(work, fixtures, {"tide-clock-citing-the-style": CLOCK_CODE}))
    assert texts.annotated("%s:%d" % (CLOCK_CODE, line)) == "%s:%s" % (CLOCK_CODE, span)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes("--pack-shares")
@pytest.mark.reports("kept-answer-good-only-on-its-text")
@pytest.mark.reads("audit-run.md", *PAIRS, "tide-clock-citing-the-style")
@pytest.mark.reads("audit-run.md", "harbor-clock-next-hour")
def test_an_answer_on_a_section_cited_from_code_falls_with_a_change_to_the_code(work, fixtures):
    root = project(work, fixtures, dict(PAIRS, **{"tide-clock-citing-the-style": CLOCK_CODE}))
    run, _ = audit_run.start(root, REPORT, spec_text.run_sub_scopes(), depth="deep", all_options=True)
    key = "%s | %s -> %s:12-14" % (HOME, CITED, CLOCK_CODE)
    assert key in run.data["judgments"]
    keep_satisfied(run, key)
    project(work, fixtures, {"harbor-clock-next-hour": CLOCK_CODE})
    assert audit_run.Run(root, root / REPORT).fp(key) != run.fp(key)
    assert not audit_run.Run(root, root / REPORT).good(key)


@pytest.mark.reads("audit-run.md", "tide-reading-checks-of-the-instructions", "tide-style", "tide-agents-naming-a-helper", "tide-helper",
                   "tide-fixture-tests")
@pytest.mark.reads("audit-skill-form.md", "registry-of-a-bread-skill", "bread-skill-in-its-form")
def test_each_check_reads_a_registered_skills_files_and_principles_held_the_shared_code_too(work, fixtures):
    root = project(work, fixtures, {
        "tide-reading-checks-of-the-instructions": CHECKS, "tide-style": STYLE, "tide-agents-naming-a-helper": "AGENTS.md",
        "tide-helper": "tools/tide-helper.txt", "tide-fixture-tests": SKILL_FOLDER + "scripts/bake.py",
        "registry-of-a-bread-skill": spec_text.REGISTRY, "bread-skill-in-its-form": SKILL_FOLDER + "SKILL.md"})
    project(work, fixtures, {"tide-fixture-tests": ".ai/skills/lib/spec-of-record/clock.py", "tide-helper": "tools/tide-clock.txt"})
    units = design_documents.independent_readings(root, spec_text.run_sub_scopes())
    of_the_skill = {SKILL_FOLDER + "SKILL.md", SKILL_FOLDER + "scripts/bake.py"}
    assert units["Agent agnostic"] == of_the_skill | {"AGENTS.md § Spec of Record", "tools/tide-helper.txt"}
    assert units["Principles held"] == of_the_skill | {".ai/skills/lib/spec-of-record/clock.py", CHECKS, spec_text.REGISTRY}

STATION = ".ai/skills/lib/spec-of-record/station.py"


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *CLOCK_CHANGE, "tide-clock-change-rule", "tide-clock-delegates", "tide-station-reading")
def test_a_predecessor_extracted_to_a_new_module_survives_reopening(work, fixtures):
    root = project(work, fixtures, dict(CLOCK_CHANGE, **{"tide-clock-change-rule": audit_run.READING_UNITS}))
    base = committed(root)
    project(work, fixtures, {"tide-clock-delegates": CLOCK_CODE, "tide-station-reading": STATION})
    run, shares = audit_run.start(root, REPORT, ["skills"], base)
    moved = STATION + "::reading"
    assert audit_run.key_of("Skill form", moved, audit_run.REPLACED + base) in keys(shares)
    reopened = audit_run.Run(root, root / REPORT)
    for texts in (run.texts, reopened.texts):
        path, lines = texts.earlier_lines(base, moved, "alone")
        assert path == CLOCK_CODE and list(lines.values()) == fixtures["tide-clock-before"].splitlines()[1:3]
        assert texts.earlier(base, STATION + "::noon", "alone") == ""


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_READS, "tide-keys-before", "tide-keys-after", "tide-keys-imported")
def test_an_unchanged_decorator_losing_imported_keys_reaches_the_prior_fixtures(work, fixtures):
    helper = "tests/spec-of-record/scripts/harbor/tides.py"
    root = project(work, fixtures, dict(CLOCK, **{"tide-keys-before": helper, "tide-keys-imported": TESTS}))
    base = committed(root)
    project(work, fixtures, {"tide-keys-after": helper})
    assert (LOW, "") in fixture_judgments(root, base, set())


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*CLOCK_CHANGE_READS, "tide-station-forecast", "tide-forecast-caller")
def test_a_bridge_export_links_the_surviving_caller_to_the_changed_definition(work, fixtures):
    root = project(work, fixtures, dict(CLOCK_CHANGE, **{"tide-station-forecast": STATION, "tide-forecast-caller": CLOCK_USERS}))
    base = committed(root)
    project(work, fixtures, {"tide-clock-after": CLOCK_CODE})
    texts = audit_run.Texts(root)
    audit_run.judgments(root, texts, ["skills"], base)
    assert texts.callers[CLOCK_USERS + "::read_tide"] == [CLOCK_CODE + "::tide"]


@pytest.mark.reads("audit-run.md", "tide-clock-value")
@pytest.mark.parametrize("reader", [
    pytest.param(key, marks=pytest.mark.reads("audit-run.md", key))
    for key in ("tide-clock-watch", "tide-clock-qualified", "tide-clock-relative", "tide-clock-sibling")
])
def test_same_named_modules_in_another_package_are_not_callers(work, fixtures, reader):
    library = ".ai/skills/lib/spec-of-record/"
    caller = library + "docks/report.py"
    target = library + "docks/clock.py::tide"
    other = library + "reef/clock.py::tide"
    for name in ("docks", "reef"):
        package = work / library / name
        package.mkdir(parents=True)
        (package / "__init__.py").touch()
        (package / "clock.py").write_text(fixtures["tide-clock-value"], encoding="utf-8")
    (work / caller).write_text(fixtures[reader], encoding="utf-8")
    references = audit_run.script_references(audit_run.Texts(work), caller, {"tide": {target, other}})
    assert list(references) == [(2, {target})]


@pytest.mark.parametrize("declaration, reader, member, script", [
    pytest.param(declaration, reader, member, script, marks=pytest.mark.reads("audit-run.md", declaration, reader))
    for declaration, reader, member, script in [
        *[(export, caller, "clock.py", "read.py")
          for export in ("tide-watch-relative", "tide-watch-absolute")
          for caller in ("tide-watch-qualified", "tide-watch-local")],
        ("tide-watch-package", "tide-watch-nested", "sub/clock.py", "report.py"),
        ("tide-watch-guarded", "tide-watch-direct", "sub/clock.py", "report.py"),
        ("tide-watch-star", "tide-watch-direct", "sub/clock.py", "report.py"),
    ]
])
def test_package_exports_retain_only_the_changed_caller(work, fixtures, declaration, reader, member, script):
    prefix = ".ai/skills/lib/spec-of-record/"
    init, caller = prefix + "docks/__init__.py", prefix + script
    texts = audit_run.Texts(work)
    texts.held[init] = fixtures[declaration].splitlines()
    texts.held[caller] = fixtures[reader].splitlines()
    target = prefix + "docks/" + member + "::tide"
    changed = {"tide": {target, prefix + "reef/clock.py::tide"}}
    exports = audit_run.script_exports(texts, "base", {init, caller}, changed)
    assert list(audit_run.script_references(texts, caller, changed, exports)) == [(2, {target})]


@pytest.mark.reads("audit-run.md", "tide-clock-reading", "tide-clock-value")
@pytest.mark.parametrize("owned", [
    False, pytest.param(True, marks=pytest.mark.reads("design-script-test-sets.md", "tides-flat-scope")),
])
def test_only_a_revision_that_owned_the_flat_library_contributes_removed_definitions(work, fixtures, owned):
    home = spec_text.SCOPE_TREE_HOME
    old, caller = ".ai/skills/lib/clock.py", ".ai/skills/read/scripts/read.py"
    texts = audit_run.Texts(work)
    texts.subjects = {caller}
    texts.held[caller] = fixtures["tide-clock-reading"].splitlines()
    prior = audit_run.Texts(work)
    source = fixtures["tide-clock-value"]
    prior.held[old] = source.splitlines()
    texts.before["base", old] = prior
    edits = {old: ((source, {1}), ("", set()))}
    if owned:
        prior.held[home] = fixtures["tides-flat-scope"].splitlines()
        texts.before["base", home] = prior
    callers = audit_run.script_callers(texts, "base", edits, {})
    if owned:
        assert callers[caller + "::read"] == [old + "::tide"]
    else:
        assert not callers


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-library-receivers")
def test_a_known_receiver_distinguishes_library_calls_from_project_references(work, fixtures):
    root = project(work, fixtures, {"tide-library-receivers": CLOCK_USERS})
    changed = {name: {CLOCK_CODE + "::" + name} for name in ("strip", "digest")}
    references = audit_run.script_references(audit_run.Texts(root), CLOCK_USERS, changed)
    assert sorted(references) == [(9, changed["strip"]), (10, changed["digest"]), (11, changed["strip"])]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", "tide-shadowed-alias")
def test_a_parameter_shadowing_an_import_can_call_a_changed_method(work, fixtures):
    root = project(work, fixtures, {"tide-shadowed-alias": CLOCK_USERS})
    changed = {"hour": {CLOCK_CODE + "::Clock.hour"}}
    references = audit_run.script_references(audit_run.Texts(root), CLOCK_USERS, changed)
    assert (5, changed["hour"]) in list(references)


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: reader-answers-in-their-form]
@pytest.mark.action("--join-answers")
@pytest.mark.reports
@pytest.mark.reads(*READS)
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-reader-answers.md", key))
    for key in ("tide-observation-null-place", "tide-observation-null-text")
])
def test_an_observation_requires_both_place_and_text(work, fixtures, key):
    run, (share,) = started(tides(work, fixtures))
    answer(run.root, share, fixtures[key])
    run.take(share)
    assert not share["observations"]
    assert any("line 1" in reason and "an observation needs a place and text" in reason for reason in share["refused"])


@pytest.mark.reads("audit-run.md", "tide-reads-removed")
@pytest.mark.parametrize("reader, provider, expected", [
    pytest.param(key, path, found, marks=pytest.mark.reads("audit-run.md", key))
    for key, path, found in (
        ("tide-reads-absolute", "suite/helpers.py", True),
        ("tide-reads-relative", "suite/helpers.py", True),
        ("tide-reader-own-package", "suite/__init__.py", True),
        ("tide-reader-parent-package", "__init__.py", True),
        ("tide-reader-provider", "suite/provider.py", True),
        ("tide-reader-provider", "other/provider.py", False),
    )
])
def test_only_readers_of_the_removed_fixture_declaration_are_kept(work, fixtures, reader, provider, expected):
    prefix = "tests/spec-of-record/scripts/"
    path = prefix + "suite/test_reader.py"
    texts = audit_run.Texts(work)
    texts.subjects = {path}
    texts.held[path] = fixtures[reader].splitlines()
    edits = {prefix + provider: ((fixtures["tide-reads-removed"], {1}), ("", set()))}
    assert audit_run.earlier_fixtures(edits, texts) == ({("file.md", "key")} if expected else set())


@pytest.mark.reads("audit-run.md", "clock-via-docks")
@pytest.mark.parametrize("key", [
    pytest.param(key, marks=pytest.mark.reads("audit-run.md", key))
    for key in ("clock-imported-by-name", "clock-imported-by-child")
])
def test_an_ordinary_import_exposes_its_module_to_a_qualified_caller(work, fixtures, key):
    prefix = ".ai/skills/lib/spec-of-record/"
    init, caller = prefix + "docks/__init__.py", prefix + "report.py"
    texts = audit_run.Texts(work)
    texts.held[init] = fixtures[key].splitlines()
    texts.held[caller] = fixtures["clock-via-docks"].splitlines()
    target = prefix + "clock.py::tide"
    changed = {"tide": {target, prefix + "reef/clock.py::tide"}}
    exports = audit_run.script_exports(texts, "base", {init, caller}, changed)
    assert list(audit_run.script_references(texts, caller, changed, exports)) == [(2, {target})]


@pytest.mark.reads("audit-run.md", "clock-tide-export")
@pytest.mark.parametrize("module", ["__init__.py", "bridge.py"])
def test_importing_a_name_depends_on_it_even_without_a_call(work, fixtures, module):
    package = ".ai/skills/lib/spec-of-record/docks/"
    importer = package + module
    target = package + "_clock.py::tide"
    texts = audit_run.Texts(work)
    texts.held[importer] = fixtures["clock-tide-export"].splitlines()
    assert list(audit_run.script_references(texts, importer, {"tide": {target}})) == [(1, {target})]


LAYERS = tuple(f"tide-layer-{index}" for index in range(10))
LAYER_READS = pytest.mark.reads("audit-run.md", "tide-layer-reader", *LAYERS)


@pytest.fixture
def aliased_exports(work, fixtures):
    prefix = ".ai/skills/lib/spec-of-record/"
    texts = audit_run.Texts(work)
    scripts = set()
    for index, key in enumerate(LAYERS):
        path = prefix + f"layer{index}.py"
        scripts.add(path)
        texts.held[path] = fixtures[key].splitlines()
    target = prefix + "layer10.py::tide"
    caller = prefix + "report.py"
    texts.held[caller] = fixtures["tide-layer-reader"].splitlines()
    changed = {"tide": {target, prefix + "reef.py::tide"}}
    exports = audit_run.script_exports(texts, "base", scripts | {caller}, changed)
    return texts, caller, changed, exports, target


@LAYER_READS
def test_many_unused_paths_to_one_module_do_not_multiply_its_exports(aliased_exports):
    _, _, _, exports, _ = aliased_exports
    assert len(exports.get("tide", {})) <= len(LAYERS)


@LAYER_READS
def test_only_the_referenced_alias_path_contributes_a_caller(aliased_exports):
    texts, caller, changed, exports, target = aliased_exports
    assert list(audit_run.script_references(texts, caller, changed, exports)) == [(2, {target})]
