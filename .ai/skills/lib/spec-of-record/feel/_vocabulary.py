"""Vocabulary for expressions."""

import re


# @canon-spec: specs/methodology/modeling-constructs.md § Defining Constructs § Declaring a Construct § Fact
# a fact's name: words separated by single spaces, each opening with a letter and holding letters, digits and
# apostrophes, a hyphen joining two runs of them; and a boolean fact's, a question, any words ending in a question mark;
# the one copy, which the construct checks read too
WORD = r"[A-Za-z][A-Za-z0-9']*(?:-[A-Za-z0-9']+)*"
NAME = re.compile(WORD + r"(?: " + WORD + r")*")
QUESTION = re.compile(r"[^,]*[^,\s]\?")

# @canon-spec: specs/methodology/modeling-constructs.md § Constructs § Decision Table
# a header computing the value its column tests, DMN's input expression, and no fact's name: one holding `+`, `*`,
# `/`, `<`, `>`, `=`, a bracket, a parenthesis, a minus between spaces, or a dot between two words, and not a question
COMPUTING = re.compile(r"[()+*/<>=\[\]]| - |[^\W\d][\w']*\.(?=[^\W\d])")

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Values
# a value as FEEL writes one, each part a group: a date, a date and time to the second, a time of day, each time with
# its offset or none, a duration of either kind; one in a named time zone is left out, since it does not write its
# offset; the one copy, which the construct checks read too
LITERAL = {
    "date and time": re.compile(r'date and time\("(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})(\.\d+)?(Z|[+-]\d{2}:\d{2})?"\)'),
    "date": re.compile(r'date\("(\d{4})-(\d{2})-(\d{2})"\)'),
    "time": re.compile(r'time\("(\d{2}):(\d{2}):(\d{2})(\.\d+)?(Z|[+-]\d{2}:\d{2})?"\)'),
    "years and months duration": re.compile(r'duration\("(-?)P(?=\d)(?:(\d+)Y)?(?:(\d+)M)?"\)'),
    "days and time duration": re.compile(
        r'duration\("(-?)P(?=\d|T\d)(?:(\d+)D)?(?:T(?=\d)(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?)?"\)'),
}

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Values
# the string an `@` value holds, a form to each kind
AT_FORMS = (
    ("date and time", re.compile(r'-?\d{4,}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2}|@[\w/+-]+)?')),
    ("date", re.compile(r'-?\d{4,}-\d{2}-\d{2}')),
    ("time", re.compile(r'\d{2}:\d{2}:\d{2}(\.\d+)?(Z|z|[+-]\d{2}:\d{2}|@[\w/+-]+)?')),
    ("years and months duration", re.compile(r'-?P(?=\d)(\d+Y)?(\d+M)?')),
    ("days and time duration", re.compile(r'-?P(?=\d|T\d)(\d+D)?(T(?=\d)(\d+H)?(\d+M)?(\d+(\.\d+)?S)?)?')),
)
DURATIONS = ("days and time duration", "years and months duration")
TEMPORAL = ("date", "date and time", "time")

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
# the words FEEL keeps for itself, which no name opens with, in the order the file lists them; the one copy, held to the
# file's list by keyword_findings
KEYWORDS = ("and", "between", "else", "every", "external", "false", "for", "function", "if", "in", "instance", "not",
            "null", "of", "or", "return", "satisfies", "some", "then", "true")

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Values
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Lists, Contexts and Functions
# the types' names, the longest first, as `instance of` and a function's parameter name them
TYPE_NAMES = sorted(["number", "string", "boolean", "date", "time", "date and time", "days and time duration",
                     "years and months duration", "list", "context", "range", "function", "Any", "Null"],
                    key=lambda n: -len(n.split()))

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
# the parts a path names on a date, a time or a duration, and the kind each gives; a range's, whose ends are of its
# own values' kind, stand in _property
PROPERTIES = {
    "date": {"year": "number", "month": "number", "day": "number", "weekday": "number"},
    "date and time": {"year": "number", "month": "number", "day": "number", "weekday": "number", "hour": "number",
                      "minute": "number", "second": "number", "time offset": "days and time duration",
                      "timezone": "string"},
    "time": {"hour": "number", "minute": "number", "second": "number", "time offset": "days and time duration",
             "timezone": "string"},
    "years and months duration": {"years": "number", "months": "number"},
    "days and time duration": {"days": "number", "hours": "number", "minutes": "number", "seconds": "number"},
}

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Functions
# every function FEEL builds in, as the file's table writes each: its name, what it takes and what it gives; and those
# also given a list's items as arguments; the one copy, held to the table on every run by function_table_findings
FUNCTION_TABLE = (
    ('date', 'from', 'date'),
    ('date', 'year, month, day', 'date'),
    ('date and time', 'date, time', 'date and time'),
    ('date and time', 'from', 'date and time'),
    ('time', 'from', 'time'),
    ('time', 'hour, minute, second, offset?', 'time'),
    ('number', 'from, grouping separator, decimal separator', 'number'),
    ('string', 'from', 'string'),
    ('duration', 'from', 'duration'),
    ('years and months duration', 'from, to', 'years and months duration'),
    ('range', 'from', 'range'),
    ('not', 'negand', 'boolean'),
    ('substring', 'string, start position, length?', 'string'),
    ('string length', 'string', 'number'),
    ('upper case', 'string', 'string'),
    ('lower case', 'string', 'string'),
    ('substring before', 'string, match', 'string'),
    ('substring after', 'string, match', 'string'),
    ('replace', 'input, pattern, replacement, flags?', 'string'),
    ('contains', 'string, match', 'boolean'),
    ('starts with', 'string, match', 'boolean'),
    ('ends with', 'string, match', 'boolean'),
    ('matches', 'input, pattern, flags?', 'boolean'),
    ('split', 'string, delimiter', 'list'),
    ('string join', 'list, delimiter?', 'string'),
    ('list contains', 'list, element', 'boolean'),
    ('count', 'list', 'number'),
    ('min', 'list', 'item'),
    ('max', 'list', 'item'),
    ('sum', 'list', 'number'),
    ('mean', 'list', 'number'),
    ('all', 'list', 'boolean'),
    ('any', 'list', 'boolean'),
    ('sublist', 'list, start position, length?', 'list'),
    ('append', 'list, item…', 'list'),
    ('concatenate', 'list…', 'list'),
    ('insert before', 'list, position, newItem', 'list'),
    ('remove', 'list, position', 'list'),
    ('list replace', 'list, position, newItem', 'list'),
    ('list replace', 'list, match, newItem', 'list'),
    ('reverse', 'list', 'list'),
    ('index of', 'list, match', 'list'),
    ('union', 'list…', 'list'),
    ('distinct values', 'list', 'list'),
    ('flatten', 'list', 'list'),
    ('product', 'list', 'number'),
    ('median', 'list', 'number'),
    ('stddev', 'list', 'number'),
    ('mode', 'list', 'list'),
    ('decimal', 'n, scale', 'number'),
    ('floor', 'n, scale?', 'number'),
    ('ceiling', 'n, scale?', 'number'),
    ('round up', 'n, scale', 'number'),
    ('round down', 'n, scale', 'number'),
    ('round half up', 'n, scale', 'number'),
    ('round half down', 'n, scale', 'number'),
    ('abs', 'n', "n's type"),
    ('modulo', 'dividend, divisor', 'number'),
    ('sqrt', 'number', 'number'),
    ('log', 'number', 'number'),
    ('exp', 'number', 'number'),
    ('odd', 'number', 'boolean'),
    ('even', 'number', 'boolean'),
    ('is', 'value1, value2', 'boolean'),
    ('before', 'point1, point2', 'boolean'),
    ('before', 'point, range', 'boolean'),
    ('before', 'range, point', 'boolean'),
    ('before', 'range1, range2', 'boolean'),
    ('after', 'point1, point2', 'boolean'),
    ('after', 'point, range', 'boolean'),
    ('after', 'range, point', 'boolean'),
    ('after', 'range1, range2', 'boolean'),
    ('meets', 'range1, range2', 'boolean'),
    ('met by', 'range1, range2', 'boolean'),
    ('overlaps', 'range1, range2', 'boolean'),
    ('overlaps before', 'range1, range2', 'boolean'),
    ('overlaps after', 'range1, range2', 'boolean'),
    ('finishes', 'point, range', 'boolean'),
    ('finishes', 'range1, range2', 'boolean'),
    ('finished by', 'range, point', 'boolean'),
    ('finished by', 'range1, range2', 'boolean'),
    ('includes', 'range, point', 'boolean'),
    ('includes', 'range1, range2', 'boolean'),
    ('during', 'point, range', 'boolean'),
    ('during', 'range1, range2', 'boolean'),
    ('starts', 'point, range', 'boolean'),
    ('starts', 'range1, range2', 'boolean'),
    ('started by', 'range, point', 'boolean'),
    ('started by', 'range1, range2', 'boolean'),
    ('coincides', 'point1, point2', 'boolean'),
    ('coincides', 'range1, range2', 'boolean'),
    ('day of year', 'date', 'number'),
    ('day of week', 'date', 'string'),
    ('month of year', 'date', 'string'),
    ('week of year', 'date', 'number'),
    ('sort', 'list, precedes', 'list'),
    ('get value', 'm, key', 'item'),
    ('get entries', 'm', 'list'),
    ('context', 'entries', 'context'),
    ('context put', 'context, key, value', 'context'),
    ('context put', 'context, keys, value', 'context'),
    ('context merge', 'contexts', 'context'),
    ('now', '`()`', 'date and time'),
    ('today', '`()`', 'date'),
)
ITEMS_AS_ARGUMENTS = {"min", "max", "sum", "mean", "all", "any", "product", "median", "stddev", "mode"}


def _arities(takes):
    """What a function takes -> (fewest arguments, most, None for any number); `()`, an empty parameter list, taking none."""
    params = [] if takes == "`()`" else [p.strip() for p in takes.split(",") if p.strip()]
    least = sum(1 for p in params if not p.endswith("?") and not p.endswith("…"))
    return least, None if any(p.endswith("…") for p in params) else len(params)
FUNCTIONS = {}
for _name, _takes, _gives in FUNCTION_TABLE:
    FUNCTIONS.setdefault(_name, []).append((_arities(_takes), _gives))
for _name in ITEMS_AS_ARGUMENTS:
    FUNCTIONS[_name].append(((1, None), FUNCTIONS[_name][0][1]))

# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions
# each function of the canon's own, as the file's table writes it: its name, what it takes with each parameter's type,
# what it gives and the values a parameter is held to; the one copy, held to the table by library_table_findings
LIBRARY = (
    ('last day of month', 'day: date', 'date', 'none'),
    ('business day?', 'day: date, calendar: context<weekend: list<number>, holidays: list<date>>', 'boolean', 'none'),
    ('following business day', 'day: date, calendar: context<weekend: list<number>, holidays: list<date>>', 'date', 'none'),
    ('preceding business day', 'day: date, calendar: context<weekend: list<number>, holidays: list<date>>', 'date', 'none'),
    ('adjust', 'day: date, convention: string, calendar: context<weekend: list<number>, holidays: list<date>>', 'date', '`convention`: `"FOLLOWING"`, `"MODFOLLOWING"`, `"PRECEDING"`, `"MODPRECEDING"`, `"NONE"`'),
    ('add business days', 'from: date, days: number, calendar: context<weekend: list<number>, holidays: list<date>>', 'date', 'none'),
)


def parameters(takes):
    """What a function of the canon's takes -> [(each parameter's name, its type)], split at the commas outside a type."""
    out, depth, cur = [], 0, ""
    for ch in takes + ",":
        depth += (ch == "<") - (ch == ">")
        if ch == "," and depth == 0:
            name, _, kind = cur.partition(":")
            out.append((name.strip(), kind.strip()))
            cur = ""
        else:
            cur += ch
    return out


def held_to(values):
    """A Values cell -> {parameter: (each value it is held to)}, `none` holding none."""
    out = {}
    for part in re.findall(r'`([^`"]+)`:((?:\s*`"[^"]*"`,?)+)', values):
        out[part[0]] = tuple(re.findall(r'"([^"]*)"', part[1]))
    return out
HELD_TO = {}
for _name, _takes, _gives, _values in LIBRARY:
    FUNCTIONS[_name] = [((len(parameters(_takes)),) * 2, _gives)]
    HELD_TO[_name] = [(p, held_to(_values).get(p)) for p, _ in parameters(_takes)]
TOKEN = re.compile(r'''\s*(?:(?P<comment>//[^\n]*|/\*.*?\*/)|(?P<at>@"(?:[^"\\]|\\.)*")|(?P<str>"(?:[^"\\]|\\.)*")
    |(?P<num>(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?)|(?P<op>\*\*|<=|>=|!=|\.\.|[-+*/<>=()\[\]{},.:?])
    |(?P<word>(?:[^\W\d]|[?'])[\w'?]*))''', re.X | re.S)
