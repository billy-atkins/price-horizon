"""Identify the authoring skills responsible for the same task."""
import pytest
import search
from audit_set import CHECKS, LIMITS, STYLE, audit_run, committed, keys, project

STATION_STACK = "specs/application/technical/stack/"
STATION_FILES = {"tide-placement-check": CHECKS, "tide-placement-method": "specs/methodology/semantic-check-methods/placement.md",
                 "tide-limits": LIMITS, "tide-style": STYLE, "tide-station-stack": STATION_STACK + "parts.md",
                 "tide-station-dependencies": STATION_STACK + "dependencies.md"}
AUTHOR_READS = ("audit-run.md", *STATION_FILES, "tide-station-authoring-skills")


def station_terms(root, base=None):
    report = ".ai/tmp/audit-specs/stations-%s.md" % (base or "full")
    run, shares = audit_run.start(root, report, ["application-specs"], base)
    tasks = [key for key, (_, _, place) in run.data["judgments"].items() if place == search.STACK_TERMS]
    pieces = [piece for share in shares if set(tasks).intersection(keys([share]))
              for piece in audit_run.share_pieces(root, share["share"])]
    return {key: run.fp(key) for key in tasks}, "\n".join(pieces)


STATION_SINGLE = {key: path for key, path in STATION_FILES.items() if not path.startswith(STATION_STACK)}
STATION_SINGLE["tide-station-complete"] = STATION_STACK.rstrip("/") + ".md"


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *STATION_SINGLE)
def test_authoring_skills_compare_each_skill_covering_the_same_task(work, fixtures):
    tasks, pieces = station_terms(project(work, fixtures, STATION_SINGLE))
    path = STATION_SINGLE["tide-station-complete"]
    rows = fixtures["tide-station-complete"].splitlines()
    expected = set()
    for skill in ("station-readings", "station-settings"):
        row = "| `%s` | Configuring Stations in Atmos |" % skill
        number = rows.index(row) + 1
        expected.add(audit_run.key_of("Placement", f"{path}:{number}-{number}", search.STACK_TERMS))
        assert row in pieces
    assert tasks.keys() == expected and "YAML" in pieces


# @canon-spec specs/methodology/working-files/check-evidence.md § Check Evidence § Script Checks [Name: kept-answer-good-only-on-its-text]
@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*AUTHOR_READS, "tide-station-task", "tide-station-renamed")
@pytest.mark.parametrize("shift", ["current", "earlier"])
def test_authoring_skills_keep_comparisons_when_only_line_offsets_change(work, fixtures, shift):
    placed = {**STATION_FILES, "tide-station-authoring-skills": STATION_STACK + "writing.md",
              "tide-station-task": STATION_STACK + "work.md"}

    def comparison(folder, padding):
        root = project(folder, fixtures, placed)
        task = root / STATION_STACK / "work.md"
        task.write_text((padding if shift == "earlier" else "") + fixtures["tide-station-task"], encoding="utf-8")
        base = committed(root)
        task.write_text((padding if shift == "current" else "") + fixtures["tide-station-renamed"], encoding="utf-8")
        return station_terms(root, base)[0]

    original = comparison(work / "a", "")
    assert len(original) == 1 and comparison(work / "b", "\n" * 9) == original


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *STATION_SINGLE, "tide-station-instructions")
def test_authoring_skills_ignore_procedure_changes(work, fixtures):
    root = project(work, fixtures, STATION_SINGLE)
    base = committed(root)
    project(work, fixtures, {"tide-station-instructions": ".ai/skills/station-readings/SKILL.md"})
    assert not station_terms(root, base)[0]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *STATION_FILES)
def test_authoring_skills_owe_no_comparison_without_entries(work, fixtures):
    assert not station_terms(project(work, fixtures, STATION_FILES))[0]


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*AUTHOR_READS)
@pytest.mark.parametrize("adding", [True, False])
def test_authoring_skills_owe_only_surviving_entries_after_a_change(work, fixtures, adding):
    choice = {"tide-station-authoring-skills": STATION_STACK + "writing.md"}
    root = project(work, fixtures, STATION_FILES if adding else {**STATION_FILES, **choice})
    base = committed(root)
    if adding:
        project(work, fixtures, choice)
    else:
        (root / STATION_STACK / "writing.md").unlink()
    tasks, pieces = station_terms(root, base)
    assert len(tasks) == int(adding)
    if adding:
        assert "writing.md" in next(iter(tasks))
        assert "Writing a gauge reading" in pieces and "Python" in pieces and "SQLite" in pieces


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*AUTHOR_READS, "tide-station-instructions")
def test_authoring_skills_read_surviving_use_with_lost_definition_across_files(work, fixtures):
    placed = {**STATION_FILES, "tide-station-authoring-skills": STATION_STACK + "writing.md",
              "tide-station-instructions": ".ai/skills/station-readings/SKILL.md"}
    tasks, pieces = station_terms(project(work / "full", fixtures, placed))
    assert len(tasks) == 1 and "SQLite" in pieces and "Read the gauge" not in pieces
    root = project(work, fixtures, placed)
    base = committed(root)
    (root / STATION_STACK / "parts.md").unlink()
    again, pieces = station_terms(root, base)
    assert again.keys() == tasks.keys() and again != tasks
    assert "earlier stack definition" in pieces and "absent tables: parts" in pieces
    assert "Writing a gauge reading" in pieces and "| Stations | Python |" in pieces and "SQLite" in pieces
    assert "Read the gauge" not in pieces


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*AUTHOR_READS)
@pytest.mark.parametrize("original, renamed, definition", [
    pytest.param(original, renamed, definition, marks=pytest.mark.reads("audit-run.md", original, renamed))
    for original, renamed, definition in [
        ("tide-station-task", "tide-station-renamed", "Writing a gauge reading means logging"),
        ("tide-station-task-table", "tide-station-renamed-table", "| Writing a gauge reading | Logging"),
    ]
])
def test_authoring_skills_reopen_a_use_when_the_task_changes_name(work, fixtures, original, renamed, definition):
    task = STATION_STACK + "work.md"
    placed = {**STATION_FILES, "tide-station-authoring-skills": STATION_STACK + "writing.md", original: task}
    prior, pieces = station_terms(project(work / "full", fixtures, placed))
    assert definition in pieces
    root = project(work, fixtures, placed)
    base = committed(root)
    project(work, fixtures, {renamed: task})
    current, pieces = station_terms(root, base)
    assert current.keys() == prior.keys() and current != prior
    assert "Registering a measurement" in pieces and definition in pieces
    assert "Writing a gauge reading for Stations" in pieces


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads(*AUTHOR_READS, "tide-station-defining-choice")
def test_authoring_skills_reopen_a_surviving_use_when_a_defining_choice_is_removed(work, fixtures):
    other = STATION_STACK + "other.md"
    placed = {**STATION_FILES, "tide-station-authoring-skills": STATION_STACK + "writing.md",
              "tide-station-defining-choice": other}
    prior, _ = station_terms(project(work / "full", fixtures, placed))
    root = project(work, fixtures, placed)
    base = committed(root)
    (root / other).unlink()
    current, pieces = station_terms(root, base)
    key, = current
    assert len(prior) == 2 and "writing.md" in key and prior[key] != current[key]
    assert "recording the tide at noon" in pieces and "Writing a gauge reading for Stations" in pieces


@pytest.mark.action("--pack-shares")
@pytest.mark.passes
@pytest.mark.reads("audit-run.md", *STATION_SINGLE, "tide-pair-families")
def test_stack_descriptions_receive_the_stack_question_and_no_directory_question(work, fixtures):
    root = project(work, fixtures, {**STATION_SINGLE, "tide-pair-families": audit_run.READING_UNITS})
    tasks, pieces = station_terms(root)
    assert tasks and "authoring-skill-terms" in pieces and "directory-placement" not in pieces
