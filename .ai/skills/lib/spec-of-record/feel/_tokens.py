"""Tokens for expressions."""

from . import _vocabulary as expressions_vocabulary


class FeelError(ValueError):
    pass


def _names_by_length(names):
    """Each name FEEL's tokens make, with its tokens, the longest first and then by name."""
    out = []
    for n in names:
        try:
            out.append((n, _tokens(n)))
        except FeelError:
            continue
    return sorted(out, key=lambda np: (-len(np[1]), np[0]))


def _tokens(text):
    out, i = [], 0
    while i < len(text):
        m = expressions_vocabulary.TOKEN.match(text, i)
        if not m or m.end() == i:
            if text[i:].strip():
                raise FeelError(f"no FEEL token at: {text[i:i + 12]}")
            break
        i = m.end()
        kind = next(k for k in ("comment", "at", "str", "num", "op", "word") if m.group(k) is not None)
        if kind != "comment":
            out.append((kind, m.group(kind)))
    return out


def _at_kind(text):
    body = text[2:-1]
    return next((k for k, p in expressions_vocabulary.AT_FORMS if p.fullmatch(body)), None)


def _shown(k):
    if isinstance(k, tuple):
        return f"{k[0]} of {k[1] or 'values'}"
    return k


def _flat(k):
    """A context's kind, its entries set aside, so it is compared as a context; any other kind as it is."""
    return "context" if isinstance(k, tuple) and k[0] == "ctx" else k
