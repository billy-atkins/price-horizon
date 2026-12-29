"""Install model for search."""

from pathlib import Path
from . import _identity as search_identity
from . import _models as search_models
from . import _requirements as search_requirements
import os
import shutil
import tempfile


def embedder():
    """-> the model, loaded on the first search needing a vector and kept for the process's life, on the threads
    `model_threads` gives: so no later search the process makes, or serves, loads it again."""

    threads = search_requirements.model_threads()
    with search_models._LOADING:
        if threads not in search_models._EMBEDDERS:
            from fastembed import TextEmbedding
            os.environ.setdefault("HF_HUB_OFFLINE", "1")
            search_models._EMBEDDERS[threads] = TextEmbedding(model_name=search_identity.MODEL, cache_dir=str(search_requirements.model_folder()), local_files_only=True, threads=threads)
            search_models.MODEL_LOADS += 1
        return search_models._EMBEDDERS[threads]


def _model_present(root):
    folder = search_requirements.model_folder()
    return folder.is_dir() and any(f.is_file() and f.suffix == ".onnx" for f in folder.rglob("*"))
REQUIREMENTS = [
    search_requirements.Requirement("a Python whose SQLite loads extensions and has full-text search", "the index is an SQLite database that searches text itself and loads the extension holding the vectors",
                "install Python from python.org, or another build whose sqlite3 module has enable_load_extension and FTS5", search_models._sqlite_present),
    search_requirements.Requirement("sqlite-vec", "writes each passage's vector in the form the index holds",
                present="sqlite_vec"),
    search_requirements.Requirement("fastembed", "runs the model on this machine that turns a passage into the vector a search by meaning ranks by",
                present="fastembed"),
    search_requirements.Requirement("numpy", "scores the passages searched by meaning, their vectors compared at once",
                present="numpy"),
    search_requirements.Requirement("tree-sitter", "parses code in the stack's languages into units, so code is searched as code",
                present="tree_sitter"),
    search_requirements.Requirement("tree-sitter-language-pack", "identifies source languages and reads selected grammars offline",
                present="tree_sitter_language_pack"),
    search_requirements.Requirement("markdown-it-py", "reads Markdown as CommonMark and its tables as GitHub Flavored Markdown, so a search by terms finds a phrase's words apart only where prose stands",
                present="markdown_it"),
    search_requirements.Requirement("uniseg", "bounds a sentence as Unicode Standard Annex #29 bounds it, so a phrase's words are found apart only within one sentence",
                present="uniseg"),
    search_requirements.Requirement("the model's files", "the model " + search_identity.MODEL + ", kept on this machine so a search sends no text anywhere and downloads nothing",
                search_models.ENTRY + " --install-model", _model_present),
]


def missing_requirements(root):
    return [r for r in REQUIREMENTS if not r.present(root)]


def requirements_report(root):
    """-> (the report's text, the count missing): each thing the search requires, present or missing, with why the
    search needs it and the command installing it."""
    missing = missing_requirements(root)
    out = []
    if missing:
        out.append(f"{search_identity.SKILL}: the search cannot run. Of the {len(REQUIREMENTS)} things it requires, {len(missing)} {'is' if len(missing) == 1 else 'are'} missing.")
    else:
        out.append(f"{search_identity.SKILL}: everything the search requires is present.")
    for r in REQUIREMENTS:
        out.append(f"  {'MISSING' if r in missing else 'present'}  {r.name}: {r.why}")
        if r in missing:
            out.append(f"           to install it: {r.install}")
    if missing:
        out.append("Every kind of search checks all of these before it reads or writes, so install each one missing, then run the search again.")
        if any(r.name == "the model's files" for r in missing) and any(r.name == "fastembed" for r in missing):
            out.append("Install fastembed before the model's files, since it downloads them.")
    return "\n".join(out), len(missing)


def check_requirements(root):
    text, count = requirements_report(root)
    if count:
        raise search_models.MissingRequirements(text)


def install_model(root):
    """Reuse an offline-verified cache, or publish a verified replacement generation, then remove each older one."""
    package = next(r for r in REQUIREMENTS if r.name == "fastembed")
    if not package.present(root):
        raise search_models.MissingRequirements(f"{search_identity.SKILL}: the required fastembed release is missing, and it downloads the model's files.\n  install it with: {package.install}")
    from fastembed import TextEmbedding

    def verify(folder):
        model = TextEmbedding(model_name=search_identity.MODEL, cache_dir=str(folder), local_files_only=True, threads=search_requirements.model_threads())
        vector, = model.embed(["a passage"])
        if len(vector) != search_identity.DIMENSIONS:
            raise ValueError("the local model returned the wrong vector dimension")

    scratch = search_requirements.home() / search_identity.SCRATCH
    scratch.mkdir(parents=True, exist_ok=True)
    try:
        folder = search_requirements.model_folder()
    except search_models.MissingRequirements:
        folder = None
    if folder is not None and folder.is_dir():
        try:
            verify(folder)
        except Exception:
            # The downloaded cache may be partial. Keep it in place while verifying the replacement.
            pass
        else:
            search_models.remove_old_models(folder)
            return folder
    generation = Path(tempfile.mkdtemp(prefix="model-", dir=scratch))
    try:
        model = TextEmbedding(model_name=search_identity.MODEL, cache_dir=str(generation), threads=search_requirements.model_threads())
        del model
        verify(generation)
        with tempfile.NamedTemporaryFile(dir=scratch, delete=False) as marker:
            temporary = Path(marker.name)
            try:
                marker.write(generation.name.encode("ascii"))
                marker.close()
                os.replace(temporary, scratch / "active-model")
            finally:
                marker.close()
                temporary.unlink(missing_ok=True)
    except Exception as error:
        shutil.rmtree(generation)
        raise search_models.MissingRequirements(f"{search_identity.SKILL}: could not install and verify {search_identity.MODEL}: {error}") from error
    search_models.remove_old_models(generation)
    return generation
