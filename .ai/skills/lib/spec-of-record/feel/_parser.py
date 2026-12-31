"""Parser for expressions."""

from . import _parse_type as expressions_parse_type
from . import _tokens as expressions_tokens
from . import _vocabulary as expressions_vocabulary


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Arithmetic and Time
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Expressions
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Functions
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Values
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Names
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Null and Three-Valued Logic
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § The Canon's Functions
# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Unary Tests
class _Parser:
    """A recursive descent over FEEL's tokens, giving each expression its kind: a name's its fact's, None where it
    cannot be told; each problem it can decide appended to `problems`."""

    def __init__(self, text, facts, known=None, used=None):
        self.toks, self.i, self.problems = expressions_tokens._tokens(text), 0, []
        self.used = used  # a list each fact the parse resolves is appended to, or None
        self.calls = []  # each built-in function the parse resolves a call of
        self.facts = {k: ("string" if v == "word" else v) for k, v in dict(facts).items()}
        self.known = known  # a name the caller knows though no fact is named it, or None
        self.bound = []  # names bound by a loop, a quantifier, a filter or a function, innermost last
        self.open = 0  # how many filters over items of unknown shape enclose the parse, their entries unnamed
        self.compared = None  # each (fact, word) a comparison of a fact with a quoted word gives, where kept, or None
        self.literals = []  # of the call being parsed, each argument's quoted value where it is one given alone, or None

    # -- tokens
    def peek(self, k=0):
        return self.toks[self.i + k] if self.i + k < len(self.toks) else (None, None)

    def at(self, *vals):
        return self.peek()[1] in vals and self.peek()[0] in ("op", "word")

    def take(self, val=None):
        tok = self.peek()
        if tok == (None, None) or val is not None and tok[1] != val:
            raise expressions_tokens.FeelError(f"expected {val or 'more'}, found {tok[1] or 'the end'}")
        self.i += 1
        return tok

    def scoped(self, names, body):
        self.bound.extend(names)
        try:
            return body()
        finally:
            del self.bound[len(self.bound) - len(names):]

    # -- grammar, loosest first (DMN 10.3.1.2, rules 2 and 4)
    def expr(self):
        if self.at("for"):
            self.take()
            binds = []
            while True:
                var = self._variable()
                items = self.disjunction()
                if self.at(".."):
                    self.take()
                    self.disjunction()
                    items = ("list", items if items in ("number",) + expressions_vocabulary.TEMPORAL else None)
                binds.append((var, items[1] if isinstance(items, tuple) else None))
                if not self.at(","):
                    break
                self.take()
            self.take("return")
            return ("list", self.scoped(binds + [("partial", ("list", None))], self.expr))
        if self.at("if"):
            self.take()
            self._truth(self.i, self.expr(), "an if's condition")
            self.take("then")
            a = self.expr()
            self.take("else")
            return self._same(a, self.expr(), "an if's two outcomes")
        if self.at("some", "every"):
            self.take()
            binds = []
            while True:
                var = self._variable()
                items = self.disjunction()
                binds.append((var, items[1] if isinstance(items, tuple) else None))
                if not self.at(","):
                    break
                self.take()
            self.take("satisfies")
            self._truth(self.i, self.scoped(binds, self.expr), "a quantifier's test")
            return "boolean"
        return self.disjunction()

    def _variable(self):
        """A loop's or a quantifier's variable, its words up to `in`, and the `in` taken."""
        words = []
        while self.peek()[0] == "word" and not (words and self.at("in")):
            words.append(self.take()[1])
        if not words:
            raise expressions_tokens.FeelError(f"no variable at: {self.peek()[1] or 'the end'}")
        self.take("in")
        return " ".join(words)

    def disjunction(self):
        start = self.i
        a = self.conjunction()
        while self.at("or"):
            self._truth(start, a, "an or")
            self.take()
            self._truth(self.i, self.conjunction(), "an or")
            a = "boolean"
        return a

    def conjunction(self):
        start = self.i
        a = self.comparison()
        while self.at("and"):
            self._truth(start, a, "an and")
            self.take()
            self._truth(self.i, self.comparison(), "an and")
            a = "boolean"
        return a

    def comparison(self):
        i0, u0 = self.i, len(self.used) if self.used is not None else 0
        a = self.additive()
        side = (self.toks[i0:self.i], self.used[u0:] if self.used is not None else [])
        if self.at("=", "!=", "<", "<=", ">", ">="):
            op = self.take()[1]
            j0, v0 = self.i, len(self.used) if self.used is not None else 0
            b = self.additive()
            if op in ("=", "!="):
                other = (self.toks[j0:self.i], self.used[v0:] if self.used is not None else [])
                self._compared(side, other[0])
                self._compared(other, side[0])
            self._same(a, b, "a comparison")
            return "boolean"
        if self.at("between"):
            self.take()
            b = self.additive()
            self.take("and")
            self._same(a, self._same(b, self.additive(), "a between's ends"), "a between")
            return "boolean"
        if self.at("in"):
            self.take()
            j0 = self.i
            # its test ends where its operand does, so an `and`, an `or` or a `then` after it is the guard's, not the test's
            if self.at("(") and self._parenthesized_tests():
                self.take("(")
                self.positive_tests(a)
                self.take(")")
            elif self.at("<", "<=", ">", ">=", "=", "!="):
                self.take()
                self._same(a, self.additive(), "a comparison")
            else:
                self.scoped([("?", a)], self.additive)
            # each of its tests, or its list's items, that is a quoted word, `=` or `!=` perhaps before it, compared
            tests = self.toks[j0:self.i]
            if len(tests) > 1 and tests[0] in (("op", "("), ("op", "[")) and tests[-1] in (("op", ")"), ("op", "]")):
                tests = tests[1:-1]
            piece, depth = [], 0
            for tok in tests + [("op", ",")]:
                if tok[0] == "op" and tok[1] in "([{":
                    depth += 1
                elif tok[0] == "op" and tok[1] in ")]}":
                    depth -= 1
                if tok == ("op", ",") and depth == 0:
                    if piece[:1] in ([("op", "=")], [("op", "!=")]):
                        piece = piece[1:]
                    self._compared(side, piece)
                    piece = []
                else:
                    piece.append(tok)
            return "boolean"
        return a

    def _compared(self, side, other):
        """Keeps (fact, word) where `side` is one fact's name alone and `other` one quoted word, each perhaps within
        parentheses, where comparisons are kept."""
        toks, names = side
        while len(toks) > 2 and toks[0] == ("op", "(") and toks[-1] == ("op", ")"):
            toks = toks[1:-1]
        while len(other) > 2 and other[0] == ("op", "(") and other[-1] == ("op", ")"):
            other = other[1:-1]
        if self.compared is None or len(names) != 1 or len(other) != 1 or other[0][0] != "str":
            return
        if [v for _, v in toks] == [v for _, v in expressions_tokens._tokens(names[0])]:
            self.compared.append((names[0], other[0][1][1:-1]))

    def _parenthesized_tests(self):
        """Whether `( … )` after `in` holds several tests, a comma at its own depth, rather than one expression."""
        depth, k = 0, self.i
        while k < len(self.toks):
            v = self.toks[k][1]
            if v in "([{" and self.toks[k][0] == "op":
                depth += 1
            elif v in ")]}" and self.toks[k][0] == "op":
                depth -= 1
                if depth == 0:
                    return False
            elif v == "," and depth == 1:
                return True
            k += 1
        return False

    def additive(self):
        a = self.multiplicative()
        while self.at("+", "-"):
            op = self.take()[1]
            a = self._arith(a, self.multiplicative(), op)
        return a

    def multiplicative(self):
        a = self.power()
        while self.at("*", "/"):
            op = self.take()[1]
            a = self._arith(a, self.power(), op)
        return a

    def power(self):
        a = self.negation()
        while self.at("**"):
            self.take()
            b = self.negation()
            self._want(a, "number", "a power")
            self._want(b, "number", "a power")
            a = "number" if a is not None else None
        return a

    def negation(self):
        if self.at("-"):
            self.take()
            a = self.negation()
            if a is not None and a != "number" and a not in expressions_vocabulary.DURATIONS:
                self.problems.append(f"a minus sign before a {expressions_tokens._shown(a)}")
            return a
        return self.instance_of()

    def instance_of(self):
        a = self.postfix()
        if self.at("instance"):
            self.take()
            self.take("of")
            self.type_()
            return "boolean"
        return a

    def type_(self):
        # the type's text, to the expression's end or, outside a type name, a closing bracket or brace, a comma or a
        # word ending it, read as parse_type reads a Type: a type name holding `and` taken whole, the longest first,
        # and `-` then `>` one arrow
        names = sorted((n.split() for n in expressions_vocabulary.TYPE_NAMES), key=len, reverse=True)
        k, depth, words = self.i, 0, []
        while k < len(self.toks):
            v = self.toks[k][1]
            n = next((p for p in names if [t[1] for t in self.toks[k:k + len(p)]] == p), None)
            if n:
                words += n
                k += len(n)
                continue
            if depth == 0 and v in (")", "]", "}", ",", "and", "or", "then", "else", "return", "satisfies"):
                break
            if v == "-" and k + 1 < len(self.toks) and self.toks[k + 1][1] == ">":
                words.append("->")
                k += 2
                continue
            depth += {"<": 1, ">": -1}.get(v, 0)
            words.append(v)
            k += 1
        text = " ".join(words).replace(" < ", "<").replace("< ", "<").replace(" >", ">")
        try:
            expressions_parse_type.parse_type(text.replace(" : ", ": ").replace(" ,", ","))
        except expressions_tokens.FeelError as e:
            self.problems.append(str(e))
        self.i = k

    def postfix(self):
        a = self.primary()
        while True:
            if self.at("."):
                self.take()
                part = self._name_words()
                a = self._property(a, part)
            elif self.at("[") and self.peek(1)[1] not in (None, ",", ")", "]"):
                # a `[` closing a range `]a..b[` opens no filter
                self.take()
                a = self._filter(a)
                self.take("]")
            elif self.at("(") and isinstance(a, tuple) and a[0] == "fn":
                a = self.call(a[1])
            elif self.at("("):
                self.take("(")
                self._arguments()
                self.take(")")
                a = None
            else:
                return a[2] if isinstance(a, tuple) and a[0] == "fn" else a

    def _name_words(self):
        words = []
        while self.peek()[0] == "word" and not (words and self.peek()[1] in expressions_vocabulary.KEYWORDS):
            words.append(self.take()[1])
        if not words:
            raise expressions_tokens.FeelError(f"no name after a dot at: {self.peek()[1] or 'the end'}")
        return " ".join(words)

    def _property(self, a, part):
        if isinstance(a, tuple) and a[0] == "fn":
            a = a[2]
        if a in expressions_vocabulary.PROPERTIES:
            if part not in expressions_vocabulary.PROPERTIES[a]:
                self.problems.append(f"a {a} holding no part named {part}")
                return None
            return expressions_vocabulary.PROPERTIES[a][part]
        if isinstance(a, tuple) and a[0] == "ctx":
            entries = dict(a[1])
            if entries and part not in entries:
                self.problems.append(f"a context holding no entry named {part}")
            return entries.get(part)
        if isinstance(a, tuple) and a[0] == "list":
            inner = a[1]
            if isinstance(inner, tuple) and inner[0] == "ctx":
                entries = dict(inner[1])
                if entries and part not in entries:
                    self.problems.append(f"a context holding no entry named {part}")
                return ("list", entries.get(part))
            return ("list", None)
        if isinstance(a, tuple) and a[0] == "range":
            parts = {"start": a[1], "end": a[1], "start included": "boolean", "end included": "boolean"}
            if part not in parts:
                self.problems.append(f"a range holding no part named {part}")
            return parts.get(part)
        if a is not None:
            self.problems.append(f"a path into a {expressions_tokens._shown(a)}, which holds no parts: {part}")
        return None

    def _filter(self, a):
        """A filter or an index: `item` and, where items are contexts, their entries in scope (DMN 10.3.2.5)."""
        item = a[1] if isinstance(a, tuple) and a[0] == "list" else (None if isinstance(a, tuple) else a)
        entries = list(item[1]) if isinstance(item, tuple) and item[0] == "ctx" else []
        self.open += 0 if entries else 1
        try:
            test = self.scoped([("item", item)] + entries, self.expr)
        finally:
            self.open -= 0 if entries else 1
        if test == "number":
            return item
        if test is None:
            return None
        if test != "boolean":
            self.problems.append(f"a filter whose test is a {expressions_tokens._shown(test)}, neither a yes or no nor a place")
        return a if isinstance(a, tuple) else ("list", a)

    def _arguments(self):
        args, named = [], False
        while not self.at(")"):
            # a parameter's name, its words up to the colon
            k = 0
            while self.peek(k)[0] == "word":
                k += 1
            name = None
            if k and self.peek(k) == ("op", ":"):
                name = " ".join(self.peek(x)[1] for x in range(k))
                self.i += k
                self.take(":")
                named = True
            # a quoted value given alone, which a parameter held to values is checked against, by its place or its name
            alone = self.peek()[0] == "str" and self.peek(1)[1] in (",", ")")
            literal = self.peek()[1][1:-1] if alone else None
            args.append(self.expr())
            self.literals.append((name, literal))
            if self.at(","):
                self.take()
        return args, named

    def call(self, fn):
        self.take("(")
        outer, self.literals = self.literals, []
        args, named = self._arguments()
        literals, self.literals = self.literals, outer
        self.take(")")
        held = dict(expressions_vocabulary.HELD_TO.get(fn, []))
        params = [p for p, _ in expressions_vocabulary.HELD_TO.get(fn, [])]
        for at, (name, literal) in enumerate(literals):
            param = name if name is not None else (params[at] if at < len(params) else None)
            if held.get(param) and literal is not None and literal not in held[param]:
                self.problems.append(f"a call giving {fn}'s {param} a value it is not held to: {literal}")
        sigs = expressions_vocabulary.FUNCTIONS[fn]
        if not named and not any(lo <= len(args) and (hi is None or len(args) <= hi) for (lo, hi), _ in sigs):
            self.problems.append(f"a call giving {fn} {len(args)} argument{'s' if len(args) != 1 else ''}, which it does not take")
        gives = next((g for (lo, hi), g in sigs if lo <= len(args) and (hi is None or len(args) <= hi)), sigs[0][1])
        if gives == "item" and fn in expressions_vocabulary.ITEMS_AS_ARGUMENTS:
            first = args[0] if args else None
            return first[1] if isinstance(first, tuple) and len(args) == 1 else (first if len(args) > 1 else None)
        if gives == "item":
            return None
        if gives.endswith("'s type"):
            first = args[0] if args else None
            return first if not isinstance(first, tuple) else None
        if gives == "list":
            return ("list", None)
        if gives == "duration":
            return None
        if gives == "range":
            return ("range", None)
        return gives

    def primary(self):
        kind, val = self.peek()
        if kind == "num":
            self.take()
            return "number"
        if kind == "str":
            self.take()
            return "string"
        if kind == "at":
            self.take()
            k = expressions_tokens._at_kind(val)
            if k is None:
                self.problems.append(f"an @ value in no form a date, a time or a duration has: {val}")
            return k
        if kind == "op" and val in ("<", "<=", ">", ">=", "=", "!="):
            # a range of one end and a comparison (DMN 10.3.2.7)
            self.take()
            return ("range", self.additive())
        if kind == "op" and val == "(":
            self.take()
            if self.at(".."):
                raise expressions_tokens.FeelError("a range open at one end written `(..`, which only `range` reads from a string")
            a = self.expr()
            if self.at(".."):
                return self._range_tail(a)
            self.take(")")
            return a
        if kind == "op" and val in ("[", "]"):
            self.take()
            if val == "[" and self.at("]"):
                self.take()
                return ("list", None)
            if self.at(".."):
                raise expressions_tokens.FeelError("a range open at one end written `[..`, which only `range` reads from a string")
            a = self.expr()
            if self.at(".."):
                return self._range_tail(a)
            if val == "]":
                raise expressions_tokens.FeelError("a range opening `]` with no `..`")
            items = [a]
            while self.at(","):
                self.take()
                items.append(self.expr())
            self.take("]")
            known = {k for k in items if k is not None and not isinstance(k, tuple)}
            return ("list", known.pop() if len(known) == 1 and None not in items else None)
        if kind == "op" and val == "{":
            self.take()
            entries = []
            while not self.at("}"):
                key = self.take()
                if key[0] == "word":
                    while self.peek()[0] == "word":
                        key = ("word", key[1] + " " + self.take()[1])
                self.take(":")
                entries.append((key[1].strip('"'), self.scoped(list(entries), self.expr)))
                if self.at(","):
                    self.take()
            self.take("}")
            return ("ctx", tuple(entries))
        if kind == "op" and val == "?":
            self.take()
            return self._bound("?")
        if kind == "word" and val in ("if", "for", "some", "every"):
            return self.expr()
        if kind == "word":
            if val == "null":
                self.take()
                return None
            if val in ("true", "false"):
                self.take()
                return "boolean"
            if val == "function":
                return self.function_definition()
            if val == "not" and self.peek(1) == ("op", "("):
                self.take()
                self.take("(")
                self._truth(self.i, self.expr(), "a not")
                self.take(")")
                return "boolean"
            return self.name()
        raise expressions_tokens.FeelError(f"no FEEL expression at: {val or 'the end'}")

    def _range_tail(self, start):
        self.take("..")
        if self.at(")", "]", "["):
            raise expressions_tokens.FeelError("a range open at one end written `..)`, which only `range` reads from a string")
        end = self.additive()
        if not self.at(")", "]", "["):
            raise expressions_tokens.FeelError(f"a range with no closing bracket at: {self.peek()[1] or 'the end'}")
        self.take()
        return ("range", self._same(start, end, "a range's ends"))

    def function_definition(self):
        self.take("function")
        self.take("(")
        params = []
        while not self.at(")"):
            words = [self.take()[1]]
            while self.peek()[0] == "word":
                words.append(self.take()[1])
            if self.at(":"):
                self.take()
                self.type_()
            params.append((" ".join(words), None))
            if self.at(","):
                self.take()
        self.take(")")
        if self.at("external"):
            self.take()
        self.scoped(params, self.expr)
        return "function"

    def _bound(self, name):
        for var, k in reversed(self.bound):
            if var == name:
                return k
        return None

    def name(self):
        """A name in scope, the longest matching run of words winning (DMN 10.3.1.6): a bound one, the innermost of two
        named alike, before a declared fact of its name, and either before a built-in function of its name."""
        bound = dict(self.bound)  # a name bound twice keeps the kind bound last, the innermost
        for n, parts in expressions_tokens._names_by_length(set(bound) | set(self.facts) | set(expressions_vocabulary.FUNCTIONS)):
            if all(self.peek(k)[1] == p[1] for k, p in enumerate(parts)):
                if n in bound:
                    self.i += len(parts)
                    return bound[n]
                if n in self.facts:
                    self.i += len(parts)
                    if self.used is not None:
                        self.used.append(n)
                    return self.facts[n]
                if self.peek(len(parts)) == ("op", "("):
                    self.i += len(parts)
                    self.calls.append(n)
                    return ("fn", n, None)
                if not self.open and self.peek(len(parts))[0] != "word":
                    self.i += len(parts)
                    return "function"
        if self.peek()[0] == "word" and self.peek()[1] in expressions_vocabulary.KEYWORDS:
            raise expressions_tokens.FeelError(f"a name opening with a word FEEL keeps: {self.peek()[1]}")
        words = []
        # a later word of a name may be one FEEL keeps; `of`, which FEEL writes only after `instance`, runs on
        while self.peek()[0] == "word" and (not words or self.peek()[1] not in expressions_vocabulary.KEYWORDS
                                            or self.peek()[1] == "of" and words[-1] != "instance"):
            words.append(self.take()[1])
        if not words:
            raise expressions_tokens.FeelError(f"no FEEL expression at: {self.peek()[1] or 'the end'}")
        name = " ".join(words)
        if self.at("("):
            self.problems.append(f"a call of a function FEEL does not build in: {name}")
        elif not self.open and not (self.known and self.known(name)):
            self.problems.append(f"a name no fact declares: {name}")
        return None

    # -- tests: a cell's unary tests (DMN 10.3.1.2, rules 7, 8 and 13 to 15)
    def unary_tests(self, value=None):
        if self.at("-") and self.peek(1) == (None, None):
            self.take()
            return
        if self.at("not") and self._closing(self.i + 1) == len(self.toks) - 1:
            self.take()
            self.take("(")
            self.positive_tests(value)
            self.take(")")
            return
        self.positive_tests(value)

    def _closing(self, k):
        """Where the parenthesis opening at token `k` closes, or None where none opens there or it never closes."""
        depth = 0
        for at in range(k, len(self.toks)):
            depth += (self.toks[at] == ("op", "(")) - (self.toks[at] == ("op", ")"))
            if depth == 0:
                return at if at > k else None
        return None

    def positive_tests(self, value=None):
        self.positive_test(value)
        while self.at(","):
            self.take()
            self.positive_test(value)

    def positive_test(self, value=None):
        if self.at("<", "<=", ">", ">=", "=", "!="):
            self.take()
            self._same(value, self.additive(), "a comparison")
            return
        self.scoped([("?", value)], self.expr)

    # -- kinds
    def _want(self, a, kind, where):
        # a list of one value is that value where a value is wanted, so a list is judged by the kind of its items
        got = expressions_tokens._flat(a[1] if isinstance(a, tuple) and a[0] == "list" else a)
        if got is not None and got != kind and (not isinstance(got, tuple) or got[0] == "range"):
            self.problems.append(f"{where} given a {expressions_tokens._shown(expressions_tokens._flat(a))}, not a {kind}")

    def _truth(self, start, a, where):
        """What stands where a yes or no is read, its tokens from `start` to here: judged by its kind, or, `null` written
        alone, perhaps within parentheses, as no boolean."""
        toks = self.toks[start:self.i]
        while len(toks) > 2 and toks[0] == ("op", "(") and toks[-1] == ("op", ")"):
            toks = toks[1:-1]
        if toks == [("word", "null")]:
            self.problems.append(f"{where} given a null, not a boolean")
        else:
            self._want(a, "boolean", where)

    def _same(self, a, b, where):
        ka = expressions_tokens._flat(a[1] if isinstance(a, tuple) and a[0] == "range" else a)
        kb = expressions_tokens._flat(b[1] if isinstance(b, tuple) and b[0] == "range" else b)
        if ka is not None and kb is not None and not isinstance(ka, tuple) and not isinstance(kb, tuple) and ka != kb \
                and {ka, kb} != {"date", "date and time"}:
            self.problems.append(f"{where} of a {expressions_tokens._shown(ka)} and a {expressions_tokens._shown(kb)}")
            return None
        return a if a is not None else b

    def _arith(self, a, b, op):
        a, b = expressions_tokens._flat(a), expressions_tokens._flat(b)
        if a is None or b is None or isinstance(a, tuple) or isinstance(b, tuple):
            return None
        if a == b == "number":
            return "number"
        if op == "+" and a == b == "string":
            return "string"
        if op in "+-" and a in expressions_vocabulary.TEMPORAL and b in expressions_vocabulary.DURATIONS and (a, b) != ("time", "years and months duration"):
            return a
        if op == "+" and a in expressions_vocabulary.DURATIONS and b in expressions_vocabulary.TEMPORAL and (b, a) != ("time", "years and months duration"):
            return b
        if op == "-" and a in expressions_vocabulary.TEMPORAL and b in expressions_vocabulary.TEMPORAL and (a == b or {a, b} == {"date", "date and time"}):
            return "days and time duration"
        if op in "+-" and a == b and a in expressions_vocabulary.DURATIONS:
            return a
        if op == "*" and {a, b} <= set(expressions_vocabulary.DURATIONS) | {"number"} and "number" in (a, b):
            return a if a in expressions_vocabulary.DURATIONS else b
        if op == "/" and a in expressions_vocabulary.DURATIONS and b == "number":
            return a
        if op == "/" and a == b and a in expressions_vocabulary.DURATIONS:
            return "number"
        self.problems.append(f"a {op} of a {expressions_tokens._shown(a)} and a {expressions_tokens._shown(b)}")
        return None


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Its Expressions
def check(text, facts, known=None, used=None):
    """A FEEL expression, and each fact it may name with its kind or None -> (its kind or None, [problem]); `known`,
    where given, tells whether a name no fact is named is one the caller knows."""
    try:
        p = _Parser(text, facts, known, used)
        kind = p.expr()
        if p.i != len(p.toks):
            raise expressions_tokens.FeelError(f"more after the expression: {p.peek()[1]}")
        if isinstance(kind, tuple) and kind[0] == "fn":
            kind = None
        return kind, p.problems
    except expressions_tokens.FeelError as e:
        return None, [f"an expression in no form FEEL has: {e}"]


def called(text, facts):
    """A FEEL expression, and each fact it may name with its kind -> the built-in functions it calls, as the parser
    resolves each name, a fact's longer name winning; none where it is in no form FEEL has."""
    try:
        p = _Parser(text, facts)
        p.expr()
        return set(p.calls)
    except expressions_tokens.FeelError:
        return set()


# @canon-spec: specs/methodology/expressions.md § Expressions § FEEL § Unary Tests
def check_tests(text, facts, value=None, known=None):
    """A cell's unary tests, the value they test of kind `value` -> [problem]."""
    try:
        p = _Parser(text, facts, known)
        p.unary_tests(value)
        if p.i != len(p.toks):
            raise expressions_tokens.FeelError(f"more after the tests: {p.peek()[1]}")
        return p.problems
    except expressions_tokens.FeelError as e:
        return [f"a cell in no form FEEL has: {e}"]


def compared(text, facts):
    """A FEEL boolean, and the facts it may name -> each (fact, word) it compares a fact with a quoted word in, by `=` or
    `!=` either way round or by `in` a list or tests, each word standing as a test of its own, wherever it stands; None
    where it is no whole expression FEEL has. A name is read as FEEL reads it, the longest run of words naming a fact
    winning (DMN 10.3.1.6)."""
    try:
        p = _Parser(text, facts, used=[])
        p.compared = []
        p.expr()
        return p.compared if p.i == len(p.toks) else None
    except expressions_tokens.FeelError:
        return None
