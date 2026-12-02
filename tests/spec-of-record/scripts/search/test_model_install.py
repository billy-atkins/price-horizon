"""The model installer verifies replacements and preserves the active cache on failure."""
from pathlib import Path

import pytest

from search_set import search


@pytest.mark.action("--install-model")
@pytest.mark.passes
@pytest.mark.parametrize("marker", [None, b"../outside", bytes([255])])
def test_partial_model_repair_verifies_before_publication_and_reuses_verified_cache(work, monkeypatch, marker):
    import fastembed
    monkeypatch.setattr(search, "home", lambda: work)
    cache = search.model_folder()
    cache.mkdir(parents=True)
    (cache / "partial.onnx").touch()
    if marker is not None:
        (cache.parent / "active-model").write_bytes(marker)
    downloads = []
    verifications = []
    active = cache.parent / "active-model"

    class Model:
        def __init__(self, *, model_name, cache_dir, threads, local_files_only=False):
            directory = Path(cache_dir)
            self.directory = directory
            self.offline = local_files_only
            if not local_files_only:
                downloads.append(directory)
                (directory / "complete.onnx").touch()
            if not (directory / "complete.onnx").exists():
                raise ValueError("incomplete model")
        def embed(self, texts):
            assert self.offline
            verifications.append((self.directory, active.read_bytes() if active.exists() else None))
            return [[0] * search.DIMENSIONS]
    monkeypatch.setattr(fastembed, "TextEmbedding", Model)
    installed = search.install_model(work)
    assert verifications == [(installed, marker)]
    assert installed != cache and search.model_folder() == installed
    assert search.install_model(work) == installed and downloads == [installed]
    assert verifications[-1] == (installed, installed.name.encode("ascii"))


@pytest.mark.action("--install-model")
@pytest.mark.reports
def test_failing_install_keeps_the_previous_model_location(work, monkeypatch):
    import fastembed
    monkeypatch.setattr(search, "home", lambda: work)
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
    monkeypatch.setattr(search, "home", lambda: work)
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
