"""Mentions for follow-ups."""

from . import _items as follow_items
import re
import reading


def mentions(item, work):
    pattern = r"(?<![\w-])" + re.escape(work) + r"(?![\w-])"
    return bool(work) and any(re.search(pattern, line.text) for line in reading.lines(item.values["body"]) if not line.fenced)


def item_revision(item):
    return follow_items.revision((item.priority + "\n" + item.text.rstrip()).encode())
