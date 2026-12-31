"""Citations for constructs."""

import re
import reading


# ---------------------------------------------------------------- Constraint

# @canon-spec: specs/methodology/sourcing-and-citation/writing-a-reference.md § Writing a Reference § A Spec of Record Address's Form
# a Spec of Record address of a section, for the checks to search a text by, its span and its form read by the one reading
class _Citations:
    """A Spec of Record address of a section in its code span, the span and the address's form each as the one reading reads
    them; read as a pattern is, its text group 1."""

    class _Match:
        def __init__(self, m):
            self._m = m

        def group(self, n=0):
            return self._m.group(0) if n == 0 else self._m.group(2)

        def start(self, n=0):
            return self._m.start(0 if n == 0 else 2)

        def end(self, n=0):
            return self._m.end(0 if n == 0 else 2)

        def span(self, n=0):
            return (self.start(n), self.end(n))

    @staticmethod
    def _cites(m):
        """Whether a code span holds a Spec of Record address of a section of a Markdown file, the same file's among them: a whole
        file's address is no section's, and a place in a file of code is no section of a spec."""
        c = reading.parse_citation(m.group(2)) if m else None
        return c is not None and bool(c.lineage) and (not c.file or c.file.endswith(".md"))

    def finditer(self, text):
        return (self._Match(m) for m in reading.SPAN.finditer(text) if self._cites(m))

    def findall(self, text):
        return [m.group(1) for m in self.finditer(text)]

    def search(self, text):
        return next(self.finditer(text), None)

    def fullmatch(self, text):
        m = reading.SPAN.fullmatch(text)
        return self._Match(m) if self._cites(m) else None

    def sub(self, repl, text):
        return reading.SPAN.sub(lambda m: (repl(self._Match(m)) if callable(repl) else repl) if self._cites(m) else m.group(0), text)

    def match(self, text):
        m = reading.SPAN.match(text)
        return self._Match(m) if self._cites(m) else None
CITATION = _Citations()

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
# an Enforced By whose value is that nothing keeps the rule, `nothing:` and words; the one copy of the form
NOTHING_ENFORCES = re.compile(r'nothing: \S')

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Constraint
# when a rule holds, as its Applies To writes it: `always`, or `after` or `before` a reference to an operation; the
# one copy of the form
APPLIES_TO = re.compile(r'always|(?P<when>after|before) (?P<cite>`[^`]+`)')

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Record Form
# a record section, which states no operation: its records under **Records:**
RECORDS_FIELD = "**Records:**"
