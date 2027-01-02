"""Commands for follow-ups."""

import follow_up_items
import spec_format
from contextlib import nullcontext
from . import _editing as follow_editing
from . import _handoffs as follow_handoffs
from . import _storage as follow_storage
import argparse
import json
import sys


def _display(text):
    """Send the same UTF-8 bytes as the list writer, without console newline translation."""
    stream = getattr(sys.stdout, "buffer", None)
    if stream is None:
        sys.stdout.write(text)
    else:
        sys.stdout.flush()
        stream.write(text.encode("utf-8"))


def _proposed_body(body, preview):
    """Only format a supplied body, before approval. Leave existing entries alone."""
    if not isinstance(body, str):
        return body
    formatted = spec_format.for_delivery(body)
    # Only compare logical lines after the formatter has seen the physical endings.
    if not preview and formatted.replace("\r\n", "\n") != body.replace("\r\n", "\n"):
        raise ValueError("preview the formatted body with --preview and supply the approved wording")
    return formatted


# @canon-spec: specs/methodology/rule-checks/follow-up.md § A Follow-up § Script Checks [Name: follow-up-change-valid]
def main(argv=None):
    parser = argparse.ArgumentParser(allow_abbrev=False, description="Manage .ai/follow-ups.md from the project root")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--show-follow-ups", nargs="?", const="", metavar="NAME")
    action.add_argument("--check-follow-ups", action="store_true")
    action.add_argument("--add-follow-up", metavar="NAME")
    action.add_argument("--update-follow-up", nargs="?", const="", metavar="NAME")
    action.add_argument("--delete-follow-up", metavar="NAME")
    parser.add_argument("--revision", help="revision from the reviewed list, or missing for a new file")
    parser.add_argument("--preview", action="store_true", help="show proposed entries without writing them")
    parser.add_argument("--line", type=int, help="heading line to disambiguate duplicate names")
    parser.add_argument("--priority", choices=follow_up_items.PRIORITIES)
    parser.add_argument("--status", choices=follow_up_items.STATES)
    for field in ("category", "location", "body", "rename"):
        parser.add_argument("--" + field)
    parser.add_argument("--fix-header", action="store_true")
    parser.add_argument("--close-fence-before", type=int, metavar="LINE")
    parser.add_argument("--handoff", nargs=2, metavar=("DESIGN", "DECISION"))
    parser.add_argument("--repair", type=json.loads, action="append", default=[], help="additional approved JSON update")
    args = parser.parse_args(argv)
    try:
        data = follow_storage.load()
        current = follow_up_items.revision(data)
        text = data.decode("utf-8") if data is not None else ""
        if args.show_follow_ups is not None or args.check_follow_ups:
            print("revision", current)
            if data is None:
                raise ValueError(f"{follow_up_items.PATH} missing, use --add-follow-up with --revision missing")
            items, _, errors = follow_up_items.parse(text)
            if args.show_follow_ups is not None:
                if args.show_follow_ups:
                    item = follow_editing.select(items, args.show_follow_ups, args.line)
                    print(f"{item.priority}, line {item.line}")
                    _display(item.text)
                else:
                    _display(text)
                return 0
        else:
            if args.revision != current:
                raise ValueError("supply the current --revision from --show-follow-ups")
            if data is None and not args.add_follow_up:
                raise ValueError("create the list with --add-follow-up first")
            if args.update_follow_up == "" and not (args.fix_header or args.repair or args.close_fence_before):
                raise ValueError("name an item or specify a repair")
            args.body = _proposed_body(args.body, args.preview)
            for repair in args.repair:
                if isinstance(repair, dict) and "body" in repair:
                    repair["body"] = _proposed_body(repair["body"], args.preview)
            text = follow_editing.edit(follow_up_items.HEADER if data is None else text, args)
            _, _, errors = follow_up_items.parse(text)
            if args.preview and not errors:
                _display(text)
                return 0
            if not errors:
                output = text.encode("utf-8")
                with follow_storage.exclusive_write(current):
                    approval = nullcontext()
                    if args.handoff:
                        if not (args.add_follow_up or args.update_follow_up):
                            raise ValueError("handoff needs an addition or update")
                        approval = follow_handoffs.approve_handoff(*args.handoff, args.rename or args.add_follow_up or args.update_follow_up, text)
                    with approval:
                        follow_storage.save(output, current)
                print("revision", follow_up_items.revision(output))
        for error in errors:
            print(error)
        print(f"{len(errors)} problems")
        return int(bool(errors))
    except (ValueError, OSError, TypeError) as exc:
        print(f"{follow_up_items.PATH}: {exc}")
        return 1
