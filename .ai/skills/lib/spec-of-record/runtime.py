"""Launch a checked, immutable Spec of Record environment. Only an update publishes one."""
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import uuid

import external_references as refs


def home():
    base = Path(os.environ.get("SPEC_OF_RECORD_HOME") or
                (Path(os.environ.get("LOCALAPPDATA", Path.home())) if os.name == "nt"
                 else Path.home() / ".local" / "share") / "spec-of-record")
    return base / (sys.platform + "-" + platform.machine().lower())


def atomic_write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w", encoding="utf-8") as out:
        out.write(value)
        out.flush()
        os.fsync(out.fileno())
    os.replace(out.name, path)


def active():
    value = (home() / "active").read_text(encoding="utf-8").strip()
    return home() / uuid.UUID(value).hex


def executable(folder):
    return folder / ("env/Scripts/python.exe" if os.name == "nt" else "env/bin/python")


def inventory():
    versions = {"Python": platform.python_version()}
    for name in refs.PACKAGES:
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            pass
    return versions


def environment(folder):
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("PYTHON", "UV_")) and k not in ("VIRTUAL_ENV", "CONDA_PREFIX")}
    env.update(PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1", UV_NO_CONFIG="1",
               UV_PYTHON_INSTALL_DIR=str(home() / "python"), UV_CACHE_DIR=str(home() / "cache"),
               SPEC_OF_RECORD_GENERATION=str(folder), PATH=str(executable(folder).parent) + os.pathsep + env.get("PATH", ""))
    return env


def verify(folder):
    python = executable(folder)
    output = subprocess.check_output([python, "-E", "-s", "-B", __file__, "--show-package-versions"],
                                     env=environment(folder), text=True)
    errors = list(refs.mismatches(json.loads(output)))
    if errors:
        raise RuntimeError("\n".join(errors))


# @canon-spec: specs/methodology/skills/authoring-a-skill.md § Authoring a Skill § A Script Missing What It Requires
def update(uv):
    """Never change an environment in use. Simultaneous publishers cannot replace each other's work. Nothing is written
    until the uv named is found to be of the release required."""
    base = home()
    uv = str(Path(uv).resolve(strict=True))
    folder = base / uuid.uuid4().hex
    env = environment(folder)
    refs.check_version("uv", subprocess.check_output([uv, "--version"], text=True, env=env).split()[1])
    series = refs.required_version("Python")
    base.mkdir(parents=True, exist_ok=True)
    with (base / "updating").open("x") as lock:
        try:
            folder.mkdir()
            def manage(*args):
                subprocess.run([uv, *args], check=True, cwd=folder, env=env)
            manage("python", "install", series, "--no-bin", *(["--no-registry"] if os.name == "nt" else []))
            manage("venv", "--managed-python", "--python", series, "--no-project", "env")
            python = executable(folder)
            manage("pip", "install", "--python", python, *map(refs.pip_requirement, refs.PACKAGES))
            verify(folder)
            subprocess.run([python, "-I", "-B", "-c",
                            "import sqlite3,sqlite_vec,tree_sitter,tree_sitter_language_pack,fastembed,pytest,markdown_it,uniseg;"
                            "db=sqlite3.connect(':memory:');db.enable_load_extension(True);sqlite_vec.load(db);"
                            "db.execute('create virtual table probe using fts5(body)')"], check=True, env=env)
            atomic_write(base / "active", folder.name)
            print("Active private interpreter:", python)
        finally:
            lock.close()
            (base / "updating").unlink()


def attempt(action, *args):
    """-> the exit status of an action on the private environment, what stopped it said with its repair."""
    try:
        return action(*args) or 0
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f"Private runtime: {error}. Run setup-spec-of-record to check or update it.", file=sys.stderr)
        return 1


def launch(args):
    """Check the private environment, then run a command in it, or print its interpreter where none is given."""
    folder = active()
    verify(folder)
    if args:
        return subprocess.call([executable(folder), "-E", "-s", "-B", *args], env=environment(folder))
    print(executable(folder))


def main(args):
    if args == ["--show-package-versions"]:
        print(json.dumps(inventory()))
        return 0
    print("Usage: runtime.py --show-package-versions")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
