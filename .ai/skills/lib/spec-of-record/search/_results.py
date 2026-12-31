"""Results for search."""

from pathlib import Path
from . import _identity as search_identity
from . import _models as search_models
from . import _requirements as search_requirements
import hashlib
import json
import os
import re
import reading
import tempfile


# ---------------------------------------------------------------------------------------------------------------------
# A search's result

class Place(str):
    """A place to read, as a result writes it: a Spec of Record address of the narrowest of a keyed part, a section or a file that
    holds every line the place gives, with its lines and, where they all stand in one, `in a table`, `in a heading` or
    `in a fenced block`, and, where it holds a phrase's words with other words between them within one sentence,
    `words apart`. It keeps what it was written from: its file, its section's heading path, its keyed part's key, its
    first and last line, and whether its words stand apart."""

    def __new__(cls, path, lineage, key, first, last, stands="", apart=False):
        cite = path + (" § " + lineage if lineage else "") + (f" [{key}]" if key else "")
        text = (f"{reading.code_span(cite)} " + (f"line {first}" if last in (None, first) else f"lines {first}-{last}") + (f", in a {stands}" if stands else "")
                + (" words apart" if apart else ""))
        place = super().__new__(cls, text)
        place.path, place.lineage, place.key, place.first, place.last, place.stands = path, lineage, key, first, first if last is None else last, stands
        place.apart = apart
        return place

    def marked_apart(self):
        """-> the same place, marked as holding a phrase's words with other words between them."""
        return Place(self.path, self.lineage, self.key, self.first, self.last, self.stands, apart=True)
PLACE = re.compile(r"(?P<ticks>`+)(?!`)(?P<cited>(?:(?!(?<!`)(?P=ticks)(?!`))[^\n])+)(?P=ticks) (?:line (?P<line>[0-9]+)|lines (?P<first>[0-9]+)-(?P<last>[0-9]+))"
                   r"(?:, in a (?:table|heading|fenced block))?(?: words apart)?(?: cites (?P<own>`+)(?!`)(?P<target>(?:(?!(?<!`)(?P=own)(?!`))[^\n])+)(?P=own))?")


def valid_place(text):
    match = PLACE.fullmatch(text)
    if match is None:
        return False
    source, single, first, last = match.group("cited", "line", "first", "last")
    path, *headings = source.split(" § ")
    if (not path.strip() or "§" in path or "\\" in path
            or re.match(r"^[a-zA-Z]:/", path) or any(part in ("", ".", "..") for part in path.split("/"))
            or any(not heading.strip() for heading in headings)):
        return False
    if single is not None:
        return bool(single.lstrip("0"))
    # Compare decimal strings so even a malformed, very long endpoint can be checked.
    first, last = first.lstrip("0"), last.lstrip("0")
    return bool(first) and (len(first), first) < (len(last), last)


class Result:
    """What a search gave, held in memory for its caller, and written whole, in the form the search skill gives a
    search's result, only to the file a caller names. The search keeps none of it."""

    def __init__(self, kind, query, narrowed, run_as, completeness, places, notes=(), target=search_identity.CURRENT_OPERATIVE, commit=None, part=None, names_nothing=(), exact=False):
        self.kind, self.narrowed, self.run_as = kind, list(narrowed), run_as
        self.query = query if kind == "pattern" else search_models.squeeze(query)
        # whether a search by terms was asked for exact, giving only where a phrase's words stand together
        self.exact = bool(exact) and kind == "terms"
        self.completeness, self.places, self.notes = completeness, list(places), list(notes)
        self.coverage = "unverified"
        # the commit its asker named to the search, and the last commit where a search of the committed files named
        # none: a result holds the first only where one was asked for, so a record copied from it pins no search
        self.target, self.commit, self.last_commit = target, commit, None
        # @canon-spec specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § The Files Before the Design's Changes
        # whether the files read were the copy's, standing in for the last commit of a project without one
        self.apply_copy = False
        # the snapshot code of the files of the target as the search answered, and, for a search of the working files,
        # the snapshot code of the operative files as it read against them
        self.snapshot = self.operative = None
        # where the question names nothing to ask of, each one of NAMES_NOTHING, and whether the answer is one the
        # search kept and gave again
        self.names_nothing, self.kept = list(names_nothing), False
        # the part of a ranking the places are: the place of the ranking the first of them is, and how many they are
        self.part = part if part or completeness == "complete" else (1, len(self.places))
        self.name = self.path = None

    def ranking_part(self):
        """-> the part of its ranking a ranked result holds, by its first place's number in the ranking and its
        last's, as `1 to 20`, or `none` where the ranking holds no place there."""
        first, count = self.part
        return f"{first} to {first + count - 1}" if count else "none"

    def body(self):
        def items(values, pad="      "):
            return "".join(f"{pad}- {v}\n" for v in values)

        out = f"    **Kind:** {self.kind} \\\n    **Query:** {self.query} \\\n" + ("    **Exact:** true \\\n" if self.exact else "") + f"    **Target:** {self.target} \\\n"
        if self.commit:
            out += f"    **Commit:** {self.commit} \\\n"
        if self.last_commit:
            out += f"    **Last Commit:** {self.last_commit} \\\n"
        if self.apply_copy:
            out += "    **Apply Copy:** true \\\n"
        if self.narrowed:
            out += "    **Narrowed To:**\n" + items(f"`{p}`" for p in self.narrowed) + "\n"
        out += f"    **Snapshot:** {self.snapshot} \\\n"
        out += f"    **Run As:** {self.run_as} \\\n    **Completeness:** {self.completeness} \\\n"
        if self.completeness == "ranked":
            out += f"    **Ranking Part:** {self.ranking_part()} \\\n"
        out += "    **Places:**" + ("\n" + items(self.places) if self.places else " none\n")
        if self.coverage != "unverified":
            out += "\n    **Coverage:** " + json.dumps(self.coverage, ensure_ascii=False) + "\n"
        if self.notes:
            out += "\n    **Notes:**\n" + items(self.notes)
        if self.operative:
            out += f"\n    **Operative Snapshot:** {self.operative}\n"
        return out

    def key(self):
        """-> the result's key, built from the kind of search, what was asked and the result's content: the kind, as
        many of the words asked as fit within MAX_NAME, a hash of the question and a hash of the content, so a copy
        whose content was changed no longer gives its key. Another part of the same ranking, or a search by terms
        asked for exact, is another question."""
        part = "\0" + self.run_as if self.completeness == "ranked" else ""
        part += "\0exact" if self.exact else ""
        asked = hashlib.sha256((self.kind + "\0" + self.query + "\0" + "\0".join(self.narrowed) + "\0" + self.target + "\0" + (self.commit or "") + part).encode()).hexdigest()[:6]
        content = hashlib.sha256(self.body().encode()).hexdigest()[:8]
        kind = self.kind.replace(" ", "-")
        suffix = f"-{asked}-{content}"
        slug = re.sub(r"[^a-z0-9]+", "-", self.query.lower()).strip("-")[:max(0, search_identity.MAX_NAME - len(kind) - len(suffix) - 1)].rstrip("-")
        return kind + ("-" + slug if slug else "") + suffix

    def text(self):
        self.name = self.key()
        return ("# Search Result\n\nThe places are places to read, never findings. They are "
                + ("every place the search found." if self.completeness == "complete" else "a part of a ranking, and never every place.")
                + "\n\n**Records:**\n  - **Result:** " + self.name + " \\\n" + self.body())

    def write(self, path):
        """Write the result whole to the file its caller names, in one operation, so the file holds the whole result
        or, where the writing fails, what it held before. The search writes no result but here."""
        path = Path(path)
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".r", delete=False) as stage:
                temporary = Path(stage.name)
                try:
                    stage.write(self.text().encode("utf-8"))
                    stage.close()
                    os.replace(temporary, path)
                finally:
                    stage.close()
                    temporary.unlink(missing_ok=True)
        except OSError as error:
            raise search_requirements.CannotSearch(f"{search_identity.SKILL}: cannot write the search's result to {path}: {error}") from error
        self.path = path
        return self.path

    # each field a result may hold after its key, in its form's order
    FORM = ("Kind", "Query", "Exact", "Target", "Commit", "Last Commit", "Apply Copy", "Narrowed To", "Snapshot", "Run As", "Completeness", "Ranking Part", "Places", "Coverage", "Notes", "Operative Snapshot")
    # each of them holding one line's text, or none
    FIELDS = ("Kind", "Query", "Exact", "Target", "Commit", "Last Commit", "Apply Copy", "Snapshot", "Operative Snapshot", "Run As", "Completeness", "Ranking Part", "Places")

    @staticmethod
    def recorded(text):
        """-> {field: its value} as a result's text holds it: each field of FIELDS it holds; its `Narrowed To`, the list
        of its paths, where it holds one; and its `Coverage`, the gaps it lists, `unverified` where it holds none, or
        None where they cannot be read."""
        held = {}
        for field in Result.FIELDS:
            f = re.search(r"^    \*\*" + field + r":\*\*(?: (.*?))?(?: \\)?$", text, re.M)
            if f:
                value = f.group(1) or ""
                held[field] = value if field == "Query" and held.get("Kind") == "pattern" else value.strip()
        narrowed = re.search(r"^    \*\*Narrowed To:\*\*\n((?:      - .*\n)*)", text, re.M)
        if narrowed:
            held["Narrowed To"] = [line.strip()[2:].strip().strip("`") for line in narrowed.group(1).splitlines()]
        match = re.search(r"^    \*\*Coverage:\*\* (.+)$", text, re.M)
        if match:
            try:
                held["Coverage"] = json.loads(match.group(1))
            except ValueError:
                held["Coverage"] = None
        else:
            held["Coverage"] = "unverified"
        return held

    @staticmethod
    def check(path):
        """-> [problems] of a result's file against the form its skill states, whatever its caller named the file: the
        hash its Result's key ends with is its content's, so a copy whose content was changed no longer gives it."""
        path = Path(path)
        text = path.read_text(encoding="utf-8")
        m = re.search(r"^  - \*\*Result:\*\* (\S+) \\\n", text, re.M)
        if not m or not text.startswith("# Search Result\n"):
            return [f"{path.name}: it is not a search's result in the form the skill states"]
        problems = []
        held = Result.recorded(text)
        coverage = held["Coverage"]
        if coverage not in ("verified", "unverified") and not (
                isinstance(coverage, list) and coverage and all(
                    isinstance(row, list) and len(row) == 5 and all(isinstance(v, str) and v for v in row)
                    for row in coverage)):
            problems.append(f"{path.name}: invalid Coverage")
        written = re.findall(r"^    \*\*([^*\n]+):\*\*", text[m.end():], re.M)
        if undeclared := [name for name in written if name not in Result.FORM]:
            problems.append(f"{path.name}: it holds a field its form does not give: {', '.join(undeclared)}")
        elif written != sorted(set(written), key=Result.FORM.index):
            problems.append(f"{path.name}: its fields stand out of their form's order, or one stands twice: {', '.join(written)}")
        if "Coverage" in written and coverage == "unverified":
            problems.append(f"{path.name}: leave out Coverage when it has its default value `unverified`")
        if held.get("Completeness") not in ("complete", "ranked", None):
            problems.append(f"{path.name}: its Completeness is `{held['Completeness']}`, neither complete nor ranked")
        for field in Result.FIELDS:
            if field not in held and field not in ("Exact", "Commit", "Last Commit", "Apply Copy", "Operative Snapshot", "Ranking Part"):
                problems.append(f"{path.name}: it holds no {field}")
        if held.get("Kind") not in search_identity.KINDS + (None,):
            problems.append(f"{path.name}: its Kind is `{held['Kind']}`, no kind of search")
        # a result holding no Exact was asked by default, its value "false" read where none is written
        if "Exact" in held and held["Exact"] not in ("true", "false"):
            problems.append(f"{path.name}: its Exact is `{held['Exact']}`, neither true nor false")
        elif held.get("Exact") == "false":
            problems.append(f"{path.name}: leave out Exact when it has its default value `false`")
        elif held.get("Exact") == "true" and held.get("Kind") != "terms":
            problems.append(f"{path.name}: it was asked for exact, and only a search by terms is")
        if held.get("Target") not in search_identity.TARGETS + (None,):
            problems.append(f"{path.name}: its Target is `{held['Target']}`, not one of {', '.join(search_identity.TARGETS)}")
        if "Target" in held:
            # a Commit is the one its asker named, a Last Commit the one a search naming none read, and an Apply Copy
            # says the copy stood in for it: a result of the committed files holds exactly one of the three, and a
            # result of another target none
            commits = [name for name in ("Commit", "Last Commit", "Apply Copy") if name in held]
            if held["Target"] in search_identity.OF_A_COMMIT and len(commits) != 1:
                problems.append(f"{path.name}: it answered over the committed files and " + ("holds neither the Commit its asker named, the Last Commit it read nor an Apply Copy" if not commits else "holds more than one of " + ", ".join(commits)))
            elif held["Target"] not in search_identity.OF_A_COMMIT and commits:
                problems.append(f"{path.name}: it holds a {commits[0]}, and its Target is not the committed files")
        if "Snapshot" in held and not search_identity.SNAPSHOT.fullmatch(held["Snapshot"]):
            problems.append(f"{path.name}: its Snapshot is `{held['Snapshot']}`, not a snapshot code, sixteen hexadecimal digits")
        if held.get("Target") == search_identity.WORKING and "\n    **Narrowed To:**" not in text:
            problems.append(f"{path.name}: it answered over the working files and holds no Narrowed To, the paths it was given")
        # an Operative Snapshot is the code of the operative files a search of the working files read against, which
        # such a result alone holds
        if held.get("Target") == search_identity.WORKING and "Operative Snapshot" not in held:
            problems.append(f"{path.name}: it answered over the working files and holds no Operative Snapshot, the code of the operative files it read against")
        elif "Operative Snapshot" in held and held.get("Target") != search_identity.WORKING:
            problems.append(f"{path.name}: it names an Operative Snapshot, and its Target is not the working files")
        elif "Operative Snapshot" in held and not search_identity.SNAPSHOT.fullmatch(held["Operative Snapshot"]):
            problems.append(f"{path.name}: its Operative Snapshot is `{held['Operative Snapshot']}`, not a snapshot code, sixteen hexadecimal digits")
        listed = re.search(r"^    \*\*Places:\*\*\n((?:      - .*(?:\n|\Z))*)", text, re.M)
        count = len(listed.group(1).splitlines()) if listed else 0
        if (held.get("Completeness") == "ranked") != ("Ranking Part" in held) and "Completeness" in held:
            problems.append(f"{path.name}: " + ("its places are a part of a ranking and it names no Ranking Part" if held["Completeness"] == "ranked" else "it names a Ranking Part, and its places are no part of a ranking"))
        elif "Ranking Part" in held:
            part = re.fullmatch(r"(\d+) to (\d+)", held["Ranking Part"])
            if not part and held["Ranking Part"] != "none":
                problems.append(f"{path.name}: its Ranking Part is `{held['Ranking Part']}`, neither `none` nor its first place's number in the ranking and its last's, as `1 to 20`")
            elif (int(part.group(2)) - int(part.group(1)) + 1 if part else 0) != count or (part and int(part.group(1)) < 1):
                problems.append(f"{path.name}: its Ranking Part is `{held['Ranking Part']}`, and it holds {count} place{'' if count == 1 else 's'}")
        for item in listed.group(1).splitlines() if listed else []:
            if not valid_place(item[8:]):
                problems.append(f"{path.name}: a place not in its form, a Spec of Record address with its lines: {item[8:]}")
            elif (" cites `" in item) != (held.get("Kind") == "cited sections"):
                problems.append(f"{path.name}: " + ("a place of a listing of cited sections that says nothing of what it refers to: " if held.get("Kind") == "cited sections" else "a place saying what it refers to, in a result that is no listing of cited sections: ") + item[8:])
        content = hashlib.sha256(text[m.end():].encode()).hexdigest()[:8]
        if not m.group(1).endswith("-" + content):
            problems.append(f"{path.name}: its content was changed since the search gave it, since its Result's key no longer ends with the hash of its content, {content}")
        return problems

    def summary(self, root):
        """-> what a command-line search prints: where the result was written and how many places it holds, never
        the places themselves, which the caller reads from the file when it chooses."""
        where = self.path if self.path else None
        if where is not None:
            where = where.resolve()
            where = where.relative_to(root).as_posix() if where.is_relative_to(root) else where.as_posix()
        count = len(self.places)
        detail = ["coverage gap: " + " | ".join(row) for row in self.coverage] if isinstance(self.coverage, list) else []
        status = self.completeness
        if self.kind == "code structure":
            status = "coverage verified" if self.coverage == "verified" else "coverage unverified"
            if detail:
                files = len({row[0] for row in self.coverage})
                inspection = "1 file requires" if files == 1 else f"{files} files require"
                status = f"coverage incomplete — {inspection} inspection"
        return "\n".join([f"{where or '(not written)'}", f"{count} place{'' if count == 1 else 's'}, {status}: places to read, never findings", *detail])
