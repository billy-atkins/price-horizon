"""The model installer verifies replacements and preserves the active cache on failure."""
from pathlib import Path
from types import SimpleNamespace

import pytest

from search_set import ask, search
import search._requirements as search_requirements


@pytest.fixture
def installing(work, monkeypatch):
    """-> what the installs of a stand-in model did: the folders downloaded into, and each folder verified with the
    active marker as it stood then."""
    import fastembed
    monkeypatch.setattr(search_requirements, "home", lambda: work)
    done = SimpleNamespace(downloaded=[], verified=[])
    active = search.model_folder().parent / "active-model"

    class Model:
        def __init__(self, *, model_name, cache_dir, threads, local_files_only=False):
            self.directory, self.offline = Path(cache_dir), local_files_only
            if not local_files_only:
                done.downloaded.append(self.directory)
                (self.directory / "complete.onnx").touch()
            if not (self.directory / "complete.onnx").exists():
                raise ValueError("incomplete model")

        def embed(self, texts):
            assert self.offline
            done.verified.append((self.directory, active.read_bytes() if active.exists() else None))
            return [[0] * search.DIMENSIONS]

    monkeypatch.setattr(fastembed, "TextEmbedding", Model)
    return done


@pytest.mark.action("--install-model")
@pytest.mark.passes
@pytest.mark.parametrize("marker", [None, b"../outside", bytes([255])], ids=["none", "outside-the-cache", "unreadable"])
def test_a_partial_model_is_replaced_by_one_verified_before_it_is_published(work, installing, marker):
    partial = search.model_folder()
    partial.mkdir(parents=True)
    (partial / "partial.onnx").touch()
    if marker is not None:
        (partial.parent / "active-model").write_bytes(marker)
    installed = search.install_model(work)
    assert installing.verified == [(installed, marker)]
    assert installed != partial and search.model_folder() == installed


@pytest.mark.action("--install-model")
@pytest.mark.passes
def test_an_install_over_a_verified_model_verifies_it_again_downloads_nothing_and_says_where_it_is(work, installing, capsys):
    installed = search.install_model(work)
    installing.downloaded.clear(), installing.verified.clear()
    assert ask(work, "--install-model") == 0 and installing.downloaded == []
    assert installing.verified == [(installed, installed.name.encode("ascii"))]
    printed = capsys.readouterr().out
    assert f"the model's files are in {installed.as_posix()}, where every search of the project finds them" in printed


@pytest.mark.action("--install-model")
@pytest.mark.passes
def test_an_install_removes_each_older_model_and_leaves_one_a_process_holds(work, installing, monkeypatch):
    installed = search.install_model(work)
    older, held = installed.parent / "model", installed.parent / "model-held"
    older.mkdir(), held.mkdir()
    rename = Path.rename

    def renamed(folder, target):
        if folder == held:
            raise PermissionError("in use")
        return rename(folder, target)

    monkeypatch.setattr(Path, "rename", renamed)
    assert search.install_model(work) == installed
    assert {folder for folder in installed.parent.iterdir() if folder.is_dir()} == {installed, held}


@pytest.mark.action("--install-model")
@pytest.mark.reports
def test_failing_install_keeps_the_previous_model_location(work, monkeypatch):
    import fastembed
    monkeypatch.setattr(search_requirements, "home", lambda: work)
    original = search.model_folder()
    original.mkdir(parents=True)
    def broken(**kwargs):
        raise OSError("download unavailable")
    monkeypatch.setattr(fastembed, "TextEmbedding", broken)
    with pytest.raises(search.MissingRequirements, match="download unavailable"):
        search.install_model(work)
    assert search.model_folder() == original and list(original.parent.iterdir()) == [original]


@pytest.mark.action("--install-model")
@pytest.mark.reports
def test_downloaded_model_that_fails_verification_is_never_published(work, monkeypatch):
    import fastembed
    monkeypatch.setattr(search_requirements, "home", lambda: work)
    previous = search.model_folder()
    previous.mkdir(parents=True)
    downloaded = []

    class BadModel:
        def __init__(self, *, cache_dir, local_files_only=False, **kwargs):
            if not local_files_only:
                downloaded.append(Path(cache_dir))

        def embed(self, texts):
            return [[0]]

    monkeypatch.setattr(fastembed, "TextEmbedding", BadModel)
    with pytest.raises(search.MissingRequirements, match="wrong vector dimension"):
        search.install_model(work)
    assert len(downloaded) == 1 and not downloaded[0].exists()
    assert search.model_folder() == previous and list(previous.parent.iterdir()) == [previous]
