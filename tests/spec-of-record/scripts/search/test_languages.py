"""The language each file of a project is read in: told by the file's name, read anew once that name changes, and asked of
no file the project ignores."""
import pytest

from search_set import reader_blocked, search, unseen
import languages
import os


@pytest.mark.action("--show-code-structure")
@pytest.mark.passes
@pytest.mark.reads("search-corpus-code.md", "ledger-tsx")
def test_identical_bytes_under_new_variant_are_reinterpreted(variant_project, opened, work):
    if reader_blocked("tsx"):
        pytest.skip("no tsx grammar on this machine")
    root = variant_project
    old, new = "code/sample.ts", "code/sample.tsx"
    (root / new).rename(root / old)
    index = opened(root, cover=[old], scratch=work / "variant-index")
    assert index.code_structure("defines", "Ledger").coverage != "verified"
    (root / old).rename(root / new)
    index.cover = [new]
    index.update()
    result = index.code_structure("defines", "Ledger")
    assert result.coverage == "verified" and result.places[0].path == new


@pytest.mark.skipif(os.name != "nt", reason="Windows console flags")
def test_a_check_of_the_ignored_files_requests_no_visible_console(work, launches):
    (work / ".git").mkdir()
    (work / "example.py").touch()
    assert languages.project_paths(work) == ["example.py"]
    assert [unseen(flags) for flags in launches] == [True]
