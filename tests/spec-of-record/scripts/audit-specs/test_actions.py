"""The audit's actions over a small project of fixtures on disk: checking the scope and listing the candidates for the
reading audits; and the entry script's wiring, taking an action's flag,
reaching its unit and exiting as it says."""
import argparse
import subprocess
import sys

import pytest
import search

from audit_set import ENTRY, entry_script, project, spec_checks, spec_text

# a project breaking no rule holds each table of its data the audit reads, each of the harbor's own
PROJECT = {"project-reading-checks": "specs/methodology/semantic-check-methods/specification-reading-checks.md",
           "project-reading-units": "specs/methodology/semantic-check-methods/reading-units.md",
           "project-methods-index": "specs/methodology/semantic-check-methods/index.md",
           "project-audit-checks": "specs/methodology/audit-script-checks.md",
           "project-code-checks": "specs/methodology/code-reading-checks.md",
           "project-checks": "specs/methodology/checks.md",
           "project-specs-index": "specs/index.md", "project-methodology-index": "specs/methodology/index.md",
           "project-skills-index": "specs/methodology/skills/index.md", "project-glossary-index": "specs/methodology/glossary/index.md",
           "project-registry-of-three-skills": "specs/methodology/skills/registered-skills.md",
           "project-glossary-of-one-term": "specs/methodology/glossary/glossary.md", "project-skill-file": ".ai/skills/harbor-guide/SKILL.md",
           "project-ignore-file": ".gitignore", "project-scope-index": "specs/methodology/scope/index.md",
           "project-skipped-steps": "specs/methodology/scope/rules-and-skills.md",
           "project-working-files-index": "specs/methodology/working-files/index.md",
           "project-working-files": "specs/methodology/working-files/kinds-of-working-file.md",
           "project-spec-style-index": "specs/methodology/spec-style/index.md",
           "project-clear-prose": "specs/methodology/spec-style/clear-prose.md",
           "project-finished-style": "specs/methodology/spec-style/what-a-finished-spec-reads-like.md",
           "project-register": "specs/methodology/external-references.md",
           "project-audit-skill": ".ai/skills/audit-specs/SKILL.md", "project-verify-skill": ".ai/skills/audit-spec-implementation/SKILL.md"}


def harbor(work, fixtures, moorings="project-moorings"):
    """-> a project breaking no rule the audit checks, its moorings file the fixture given."""
    return project(work, fixtures, {**PROJECT, moorings: "specs/moorings.md"})


def every_path(path):
    return True


def run(action, root, *values, detail=False):
    return action(argparse.Namespace(detail=detail), root, every_path, list(values) or None)


@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_checking_a_project_breaking_no_rule_finds_nothing(fixtures, work, capsys):
    assert run(entry_script().check_scope, harbor(work, fixtures)) == 0
    assert capsys.readouterr().out.strip().endswith("0 findings across 24 files")


@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-numbered", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_checking_a_project_reports_each_finding_under_its_rule(fixtures, work, capsys):
    assert run(entry_script().check_scope, harbor(work, fixtures, "project-moorings-numbered")) == 1
    out = capsys.readouterr().out
    lines = [line.strip() for line in out.splitlines()]
    rule = lines.index("sourcing-and-citation/titling-a-heading.md § Titling a Heading")
    assert lines[rule + 1] == "specs/moorings.md"
    assert "ordinal" in lines[rule + 2] and "1. Swinging Moorings" in lines[rule + 2]
    assert out.strip().endswith("1 finding across 24 files")


@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-numbered", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_checking_a_sub_scope_says_how_many_findings_stand_outside_it(fixtures, work, capsys):
    action, root = entry_script().check_scope, harbor(work, fixtures, "project-moorings-numbered")
    assert action(argparse.Namespace(detail=False), root, lambda path: path != "specs/moorings.md", None) == 0
    assert "0 findings across 23 files\n1 more outside the sub-scopes chosen; run without --sub-scope to list them" in capsys.readouterr().out


@pytest.mark.action("--list-candidates")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_listing_candidates_in_a_project_holding_none_lists_no_place(fixtures, work, capsys):
    assert run(entry_script().list_candidates, harbor(work, fixtures), detail=True) == 0
    assert [line for line in capsys.readouterr().out.split("\n") if line.startswith("  ")] == []


@pytest.mark.action("--list-candidates")
@pytest.mark.reads("audit-whole-project.md", "project-registry-of-one-skill", "project-skill-naming-an-application-spec")
@pytest.mark.parametrize("skill, listed", [
    pytest.param("harbor-guide", [(".ai/skills/harbor-guide/SKILL.md", 10, "specs/application/technical/harbor/tides.md")],
                 marks=pytest.mark.reports, id="registered"),
    pytest.param("port-operations", [], marks=pytest.mark.passes, id="unregistered"),
])
def test_only_a_registered_skill_is_read_for_candidates(fixtures, work, skill, listed):
    root = project(work, fixtures, {"project-registry-of-one-skill": spec_text.REGISTRY,
                                    "project-skill-naming-an-application-spec": ".ai/skills/%s/SKILL.md" % skill})
    assert [(path, line, context) for path, line, _, context in search.skill_candidates(root)] == listed


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-glossary-index", "project-glossary-of-one-term",
    "project-ignore-file", "project-methodology-index", "project-moorings", "project-register", "project-registry-of-three-skills",
    "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps", "project-spec-style-index",
    "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_listing_candidates_lists_each_table_of_words_the_project_holds_none_of(fixtures, work, capsys):
    placed = {k: p for k, p in PROJECT.items() if k not in ("project-clear-prose", "project-finished-style")}
    assert run(entry_script().list_candidates, project(work, fixtures, {**placed, "project-moorings": "specs/moorings.md"}), detail=True) == 0
    out = capsys.readouterr().out
    assert "  specs/methodology/spec-style/clear-prose.md:0  [missing table]\n    no Clear Prose tables of words to read the prose against\n" in out
    assert ("  specs/methodology/spec-style/what-a-finished-spec-reads-like.md:0  [missing records]\n"
            "    no records of a finished spec's drafting residue to read the specs against\n") in out


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-counting-boats", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_listing_candidates_lists_a_count_and_a_direction_where_they_stand(fixtures, work, capsys):
    assert run(entry_script().list_candidates, harbor(work, fixtures, "project-moorings-counting-boats")) == 0
    out = capsys.readouterr().out
    numbers = out.split("Candidates for the Ordinals and counts audit: numbers")[1].split("\nCandidates")[0]
    direction = out.split("text pointed at by direction")[1].split("\nCandidates")[0]
    assert "specs/moorings.md:3" in numbers and "specs/moorings.md:3" in direction


@pytest.mark.action("--list-candidates")
@pytest.mark.reports
def test_candidate_command_reports_the_passage_supplied_by_search(work, monkeypatch, capsys):
    def found(root):
        assert root == work
        return [("Markup candidates", [("specs/harbor.md", 17, "markup", "Harbor schedule")], False)]

    monkeypatch.setattr(search, "candidate_groups", found)
    assert run(entry_script().list_candidates, work, detail=True) == 0
    assert "specs/harbor.md:17  [markup]\n    Harbor schedule" in capsys.readouterr().out


@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings-numbered", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_the_entry_script_takes_a_flag_reaches_its_action_and_exits_as_it_says(fixtures, work):
    root = harbor(work, fixtures, "project-moorings-numbered")
    done = subprocess.run([sys.executable, "-B", str(ENTRY), "--check-scope", "--root", str(root)],
                          capture_output=True, text=True, encoding="utf-8", **spec_text.background_worker())
    assert done.returncode == 1
    assert "specs/moorings.md" in done.stdout and "1. Swinging Moorings" in done.stdout
    assert done.stdout.strip().endswith("1 finding across 24 files")


# @canon-spec specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]
@pytest.mark.action("--check-scope")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-audit-skill-without-its-view", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_a_skill_whose_view_of_its_checks_differs_from_its_sources_is_reported(fixtures, work, capsys):
    root = harbor(work, fixtures)
    (root / PROJECT["project-audit-skill"]).write_text(fixtures["project-audit-skill-without-its-view"], encoding="utf-8", newline="\n")
    assert run(entry_script().check_scope, root) == 1
    assert "the skill's view of its checks differs from its sources: run --write-checks-view" in capsys.readouterr().out


# @canon-spec specs/methodology/sourcing-and-citation/keeping-specs-in-sync.md § Keeping Specs in Sync § Materialized Views § Script Checks [Name: audit-skill-holds-its-checks-view]
@pytest.mark.action("--check-scope")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_a_skill_holding_the_view_its_sources_give_passes(fixtures, work):
    assert run(entry_script().check_scope, harbor(work, fixtures)) == 0


@pytest.mark.action("--write-checks-view")
@pytest.mark.passes
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-audit-skill-without-its-view", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_the_view_is_written_as_its_sources_give_it_under_its_key_and_required_columns(fixtures, work):
    root = harbor(work, fixtures)
    skill = root / PROJECT["project-audit-skill"]
    held = skill.read_text(encoding="utf-8")
    skill.write_text(fixtures["project-audit-skill-without-its-view"], encoding="utf-8", newline="\n")
    assert run(entry_script().write_view, root) == 0
    assert skill.read_text(encoding="utf-8").split("## The audits")[1].split("**Reference Key:**")[1] == held.split("**Reference Key:**")[1]


@pytest.mark.action("--write-checks-view")
@pytest.mark.reports
@pytest.mark.reads("audit-whole-project.md", "project-reading-checks", "project-reading-units", "project-methods-index", "project-code-checks", "project-checks", "project-audit-checks",
    "project-audit-skill", "project-audit-skill-without-its-audits", "project-clear-prose", "project-finished-style", "project-glossary-index",
    "project-glossary-of-one-term", "project-ignore-file", "project-methodology-index", "project-moorings", "project-register",
    "project-registry-of-three-skills", "project-scope-index", "project-skill-file", "project-skills-index", "project-skipped-steps",
    "project-spec-style-index", "project-specs-index", "project-verify-skill", "project-working-files", "project-working-files-index")
def test_the_view_is_refused_a_skill_holding_no_section_on_the_audits(fixtures, work, capsys):
    root = harbor(work, fixtures)
    skill = root / PROJECT["project-audit-skill"]
    held = fixtures["project-audit-skill-without-its-audits"]
    skill.write_text(held, encoding="utf-8", newline="\n")
    assert run(entry_script().write_view, root) == 1
    assert "holds no section on the audits to write the view into" in capsys.readouterr().out
    assert skill.read_text(encoding="utf-8") == held


@pytest.mark.parametrize("given, said", [
    ([], "usage: audit-specs.py"),
    pytest.param(["--write-checks-view", "--root", "elsewhere"], "holds no specs/ directory",
                 marks=[pytest.mark.action("--write-checks-view"), pytest.mark.reports]),
    pytest.param(["--check-scope", "--root", "elsewhere"], "holds no specs/ directory",
                 marks=[pytest.mark.action("--check-scope"), pytest.mark.reports]),
])
def test_the_entry_script_refuses_a_run_it_cannot_make(work, given, said):
    done = subprocess.run([sys.executable, "-B", str(ENTRY)] + given, capture_output=True, text=True, encoding="utf-8", cwd=work, **spec_text.background_worker())
    assert done.returncode == 2 and said in done.stderr


@pytest.mark.reads("audit-canon-named.md", "bread-code-naming-a-section-after-code")
def test_a_script_s_prose_holds_its_one_line_docstring_and_no_comment_after_code(fixtures, work):
    root = project(work, fixtures, {"bread-code-naming-a-section-after-code": "prove.py"})
    assert spec_checks.script_lines(root / "prove.py") == [(2, '    """-> the loaf, proved for an hour."""')]
