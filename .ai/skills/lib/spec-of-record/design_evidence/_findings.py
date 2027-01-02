"""Findings for design documents."""

from . import _field_of as design_field_of
from . import _forms as design_forms
from . import _judgments as design_judgments
from . import _legacy_places as design_legacy_places
from . import _part_span as design_part_span
from . import _plan as design_plan
from . import _report_fields as design_report_fields
from . import _report_form as design_report_form
from . import _require as design_require
from . import _research_view as design_research_view
from . import _sections as design_sections
from . import _step_form as design_step_form
from . import _vocabulary as design_vocabulary
import record_types
import constructs
from . import _drafts as design_drafts


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: audit-observations-carried]
def audit_observation_problems(rep, run, text):
    """-> [message]: an audit run's report holding no Review Observations part, or one out of its form, and a review
    observation of it that its triage holds as no observation under its key."""
    body = design_part_span.section(text, design_report_form.RUN_OBSERVATIONS)
    if body is None:
        return ["%s holds no %s part, which every audit run's report holds, `none` where it noticed none"
                % (run, design_report_form.RUN_OBSERVATIONS)]
    if body.strip() == "none":
        return []
    items = design_field_of.records_read(body)
    if not items:
        return ["%s's %s part holds neither `none` nor records in a Finding's form" % (run, design_report_form.RUN_OBSERVATIONS)]
    held, out = {f.get("Finding", "") for f in rep["records"]["Findings"] if f.get("Verdict") == "review observation"}, []
    for it in items:
        values = {f["key"]: str(record_types.value_of(f)).strip() for f in it["fields"] or []}
        key = values.get("Finding", "")
        if not key or values.get("Verdict") != "review observation" or not {"Description", "Rationale"} <= set(values):
            out.append("%s's %s part holds a record out of a Finding's form, its key, its Verdict review "
                       "observation, its Description and its Rationale: %s" % (run, design_report_form.RUN_OBSERVATIONS, key or "no key"))
        elif key not in held:
            out.append("the triage leaves out review observation %s of %s, which it holds as a Finding of its own "
                       "under its key" % (key, run))
    return out


def change_places(change):
    """-> the places a change records: each Changed Place's Place, or, in a report settled before a change recorded
    its Changed Places, each item of its Places."""
    value = change.get("Places", "")
    if isinstance(value, list):
        return [p for r in value if isinstance(r, dict) for p in [design_report_fields.place_of(r.get("Place", ""))] if p]
    return design_report_fields.place_list(value)


def cause_change(s, rep, report_rel):
    """-> the Changed Places of the Proposed Change of the Cause of the report a Settlement names, else []."""
    key = design_judgments.cause_key(s.get("Cause", ""), report_rel)
    return [p for c in rep["records"]["Causes"] if key and c.get("Cause") == key
            for change in c.get("Proposed Change") or [] if isinstance(change, dict)
            for p in (change.get("Places") if isinstance(change.get("Places"), list) else []) if isinstance(p, dict)]


def own_places(s):
    """-> the Changed Places a Settlement's own Places records, else []."""
    return [p for p in (s.get("Places") if isinstance(s.get("Places"), list) else []) if isinstance(p, dict)]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
def users_call(s, rep, report_rel, kind, applied=False):
    """Identify a reserved decision independently of who discovered the issue."""
    if s.get("Verdict") == "dropped":
        return None
    change = own_places(s) + cause_change(s, rep, report_rel)
    found = design_legacy_places.findings_of(rep, s)
    repair = applied and s.get("Required By") in design_report_fields.REQUIRED_BY and s["Required By"] != "nothing"
    observation = repair and s.get("Sift") == "required repair" and s.get("Verdict") == "review observation"
    records = [("its", s)] + [("Finding %s's" % f.get("Finding", ""), f) for f in found
                               if not (f.get("Verdict") == design_report_fields.MARKS[0] and design_report_fields.CONFIRMED_BY in s)]
    reserved = None
    for who, rec in records:
        verdict = rec.get("Verdict")
        if observation and verdict == "review observation":
            continue
        if verdict == "not caused" and s.get("Verdict") == "not caused" and applied and (repair or not change):
            continue
        if verdict in (design_report_fields.MARKS[0], "review observation", "set aside", "not caused"):
            reserved = "%s Verdict is %s" % (who, verdict)
            break
    placed = next((rec["Lies In"] for rec in [s] + found if rec.get("Lies In") in ("the design plan", "handed on")), None)
    if placed and not reserved:
        reserved = "its findings lie %s, by its own Lies In or a Finding's" % ("in the design plan" if placed == "the design plan" else placed)
    unsupported = bool(change or s.get("Sift") == "required repair") and s.get("Required By") == "nothing"
    tertiary = any(item.get("Order") == design_report_fields.ORDERS[2] for item in [s] + change)
    table = design_drafts.draft_decision_table("When a Report Shows the Call the User's",
                                               "specs/methodology/working-files/checks-report/what-the-design-script-checks.md", 4)
    result = constructs.evaluate(*table, ["Shown as the user's?"], {
        "Reserved decision?": bool(reserved), "Unsupported change?": unsupported,
        "Before application?": not applied, "Tertiary?": tertiary})["Shown as the user's?"]
    if result == "false":
        return None
    if reserved:
        return reserved
    if unsupported:
        return "a change settling its findings is made, and nothing requires them"
    return "its findings are tertiary, or a change settling them reaches a tertiary place"



def settlement_line(s):
    """-> a Settlement as a problem names it, by its line and its key."""
    return "line %d, Settlement %s" % (s["_line"] + 1, s.get("Settlement", ""))


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
def justified_problems(rep, ctx):
    """-> [(rule, message)]: a Settlement holding Justifying Goals or Justifying Rules other than its Required By names,
    or naming in its Justifying Goals a goal the design does not hold."""
    out, rule, cond = [], ctx["rule"]("Settlement"), []
    for s in rep["settlements"]:
        where, named = settlement_line(s), design_report_fields.REQUIRED_BY.get(s.get("Required By"))
        if named is not None:
            for key in ("Justifying Goals", "Justifying Rules"):
                design_require.require(cond, where, s, key, key in named, "where its Required By names the %s" % key.split()[1].lower())
        plan = design_plan.read_plan(ctx["design_text"])
        entries = ctx["entries"]
        # The builder writes the settlement after hand-back. The log position preserves its version at entry.
        own = next((i for i, (kind, n, _) in enumerate(entries) if "%s-%d" % (kind, n) == ctx["entry"]), len(entries))
        settled_at = design_vocabulary.design_version(entries[:own], design_vocabulary.steer_changes(ctx["design_text"]))
        out += [(rule, "%s's Justifying Goals name %s, which is no design goal's Name at settlement" % (where, g))
                for g in design_research_view.names_of_text(s.get("Justifying Goals", ""))
                if not design_step_form.resolve_report_name(plan, "goal", g, settled_at)]
    return out + [(rule, c) for c in cond]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec: specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts
def authority_problems(rep, ctx):
    """-> [(rule, message)]: a Settlement holding its Fix Authority the builder's where the report shows the call the
    user's, or a Fix Authority where its findings take no fix; one holding a User Decision where its Fix Authority is
    not the user's, or none where it is; and, at whatever order it stands, one approving its fix under its goal whose
    Required By names no goal, and one approving its fix as one no goal requires whose Required By names the goals."""
    out, rule, cond = [], ctx["rule"]("Settlement"), []
    for s in rep["settlements"]:
        where = settlement_line(s)
        # Keep the original observation when the builder must repair the issue.
        # Departing from a writer's mark still requires a separate decision.
        observation = s.get("Verdict") == "review observation" and "Sift" not in ctx.get("written_before", ())
        originals = design_legacy_places.findings_of(rep, s) if observation else []
        departs = observation and any(f.get("Verdict") in design_report_fields.MARKS and not (f.get("Verdict") == design_report_fields.MARKS[0] and design_report_fields.CONFIRMED_BY in s)
                                      for f in originals)
        repair = observation and s.get("Sift") == "required repair"
        if repair:
            if (not ctx.get("applied") or not originals or any(f.get("Verdict") != "review observation" for f in originals)
                    or not design_report_fields.REQUIRED_BY.get(s.get("Required By"))
                    or s.get("Fix Authority") != design_report_fields.AUTHORITIES[0]):
                out.append((rule, "%s: a required repair needs applied work, the original observation, justification "
                                  "and the builder's authority" % where))
        design_require.require(cond, where, s, "Fix Authority", s.get("Verdict") != "dropped" and (not observation or departs or repair),
                "where its Verdict is other than dropped or a review observation, or is a review observation requiring repair "
                "or departing from a writer's mark")
        if "Fix Authority" not in s:
            design_require.require(cond, where, s, "User Decision", False, "where its Fix Authority is the user's")
        why = users_call(s, rep, ctx["report_rel"], ctx["kind"], ctx.get("applied", False))
        if why and s.get("Fix Authority") == design_report_fields.AUTHORITIES[0]:
            out.append((rule, "%s holds Fix Authority %s, where Whose Fix It Is gives the user the call: %s"
                        % (where, design_report_fields.AUTHORITIES[0], why)))
        if s.get("Fix Authority") in design_report_fields.AUTHORITIES:
            design_require.require(cond, where, s, "User Decision", s["Fix Authority"] == design_report_fields.AUTHORITIES[1], "where its Fix Authority is the user's")
        # each fix the user approves says whether a goal requires it, at whatever order it stands: one approved under its
        # goal is made under a goal its Justifying Goals name, held to the design's goals above, and one a goal
        # requires is approved under that goal and never as a fix no goal requires
        goals = "Justifying Goals" in design_report_fields.REQUIRED_BY.get(s.get("Required By"), ())
        if s.get("User Decision") == design_report_fields.UNDER_ITS_GOAL and not goals:
            out.append((rule, "%s holds User Decision %s, where its Required By names no goal to make the fix under"
                        % (where, design_report_fields.UNDER_ITS_GOAL)))
        if s.get("User Decision") == design_report_fields.FIX_APPROVED and goals:
            out.append((rule, "%s holds User Decision %s, where its Required By names the goals: a goal requires its fix, "
                        "so it is %s" % (where, design_report_fields.FIX_APPROVED, design_report_fields.UNDER_ITS_GOAL)))
    return out + [(rule, c) for c in cond]

# @canon-spec: specs/methodology/working-files/checks-report/settlement.md § Settlement § Sifts
SIFTS = ("kept", "passed over", "required repair")


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
def sift_problems(rep, ctx):
    """-> [(rule, message)]: a Settlement of a review observation holding no Sift, any other holding one, a kept Sift
    holding no Kept As, any other holding one, and a kept Sift whose Kept As kept_as_problems refuses. A report settled
    before the sift is held to none of it."""
    out, rule, cond = [], ctx["rule"]("Settlement"), []
    for s in [] if "Sift" in ctx.get("written_before", ()) else rep["settlements"]:
        where, kept = settlement_line(s), s.get("Sift") == SIFTS[0]
        design_require.require(cond, where, s, "Sift", s.get("Verdict") == "review observation", "where its Verdict is a review observation")
        design_require.require(cond, where, s, "Kept As", kept, "where its Sift is kept")
        if kept:
            out += [(rule, p) for p in kept_as_problems(s, rep, ctx, where)]
    return out + [(rule, c) for c in cond]


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
def kept_as_problems(s, rep, ctx, where):
    """-> [message]: a kept Sift naming in its Kept As no record of the design's Kept Observations, or, for a Finding it
    settles, no record whose Source names that Finding by the report and its key."""
    records = {r.get("Name", ""): r for r in design_sections.observation_records(ctx["design_text"]) or []}
    named = [n.strip().lstrip("-").strip().strip("`") for n in s.get("Kept As", "").split("\n") if n.strip()]
    out = ["%s's Kept As names %s, which is no record of the design's Kept Observations" % (where, n)
           for n in named if n not in records]
    sources = {design_report_fields.place_key(p) for p in (design_report_fields.place_of(records[n].get("Source", "")) for n in named if n in records) if p}
    for key in design_judgments.settled_findings(s):
        if (ctx["report_rel"], "Findings", "Finding: " + key) not in sources:
            out.append("%s keeps Finding %s, but its Kept As names no record of the design's Kept Observations whose Source "
                       "names that Finding" % (where, key))
    return out


# @canon-spec: specs/methodology/design-workflow/design-refactor-refine.md § Design, Refactor, Refine § Converging, or Not § A Design Flaw
# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: departures-reasoned]
def departure_problems(rep, ctx):
    """-> [(rule, message)]: a Settlement departing from a finding it settles, in Verdict, in Lies In or in Lands On,
    holding no Departure Reason, a departure in Verdict from a writer's design flaw to the verdict its Confirmed By's
    research confirmed aside; one settling a finding its writer marked a design flaw as a verdict other than a design
    flaw or set aside, whoever has the call on it, naming in no Confirmed By the research report confirming that verdict; and one holding a Confirmed By where it settles no such finding so, or
    naming in it no report a `handed-off-judgment` entry of the design's log names. A Lands On is compared by the
    place it names, `none` or no Lands On naming none, and a Lies In only where the finding holds one. A report the log
    holds already, settled before a field none of its Settlements holds, is refused for nothing that field is checked
    for: for no departure where none holds a Departure Reason, and for no confirmation where none holds a Confirmed By."""
    out, rule = [], ctx["rule"]("Settlement")
    lands = lambda rec: design_report_fields.place_key(design_report_fields.place_of(rec.get(design_report_fields.LANDS_ON, "")) or ("", None, None))
    research = {design_report_fields.rel_to(design_report_fields.report_file(ctx["design_path"], k, n), ctx["root"]) for k, n, _ in ctx["entries"] if k == design_report_fields.JUDGMENT}
    for s in rep["settlements"]:
        where = "line %d, Settlement %s" % (s["_line"] + 1, s.get("Settlement", ""))
        found, confirmed = design_legacy_places.findings_of(rep, s), design_report_fields.CONFIRMED_BY in s
        # a writer's design flaw settled as a verdict other than a design flaw or set aside, which research distilled
        # from its issue confirms
        reported = [f for f in found if f.get("Verdict") == design_report_fields.MARKS[0] and s.get("Verdict") not in (design_report_fields.MARKS[0], "set aside")]
        if design_report_fields.CONFIRMED_BY not in ctx.get("written_before", ()):
            if confirmed and not reported:
                out.append((rule, "%s holds a %s, which its form gives it only where it settles a finding its writer "
                            "marked a design flaw as a verdict other than a design flaw or set aside" % (where, design_report_fields.CONFIRMED_BY)))
            elif confirmed:
                place = design_report_fields.place_of(s[design_report_fields.CONFIRMED_BY].strip())
                if place and not (place[1] is None and place[0] in research):
                    out.append((rule, "%s's %s names %s, which is no research report a %s entry of the design's log "
                                "names" % (where, design_report_fields.CONFIRMED_BY, s[design_report_fields.CONFIRMED_BY].strip(), design_report_fields.JUDGMENT)))
            elif reported:
                out += [(rule, "%s settles Finding %s, which its writer marked a design flaw, as %s, and names in no %s "
                         "the research report confirming that verdict"
                         % (where, f.get("Finding", ""), s.get("Verdict", "no verdict"), design_report_fields.CONFIRMED_BY)) for f in reported]
        if design_report_fields.DEPARTURE_REASON in s or design_report_fields.DEPARTURE_REASON in ctx.get("written_before", ()):
            continue
        for f in found:
            departs = [field for field, differs in (
                ("Verdict", f.get("Verdict") != s.get("Verdict") and not (confirmed and f in reported)),
                ("Lies In", "Lies In" in f and f.get("Lies In") != s.get("Lies In")),
                (design_report_fields.LANDS_ON, lands(f) != lands(s))) if differs]
            if departs:
                out.append((rule, "%s departs from Finding %s in %s and holds no %s"
                            % (where, f.get("Finding", ""), " and ".join(departs), design_report_fields.DEPARTURE_REASON)))
    return out


def deeper(order):
    """-> the order one deeper than an order, a tertiary's staying tertiary."""
    return design_report_fields.ORDERS[min(design_report_fields.ORDERS.index(order) + 1, len(design_report_fields.ORDERS) - 1)] if order in design_report_fields.ORDERS else design_report_fields.ORDERS[0]


def earlier_order(place, reports):
    """-> the order of the earlier change a Lands On names, as the canon has the design script work it out: the
    shallowest Order among the Settlements naming the Cause whose Proposed Change made it, or the Order of the
    Settlement whose Places record it, primary where a report settled before Orders holds none, whatever User Decision
    those Settlements hold, so no decision starts a line again; None where no report of the design's current major
    version holds it."""
    path, part, selector = place
    held = reports.get(path)
    if held is None or not selector or ": " not in selector:
        return None
    key, value = selector.split(": ", 1)
    if part == "Causes" and key == "Cause":
        if not any(c.get("Cause") == value for c in held["records"]["Causes"]):
            return None
        naming = [x for x in held["settlements"] if design_judgments.cause_key(x.get("Cause", ""), path) == value]
    elif part == "Settlement" and key == "Settlement":
        naming = [x for x in held["settlements"] if x.get("Settlement") == value][:1]
        if not naming:
            return None
    else:
        return None
    orders = [x.get("Order") for x in naming if x.get("Order") in design_report_fields.ORDERS]
    return min(orders, key=design_report_fields.ORDERS.index) if orders else design_report_fields.ORDERS[0]


def is_change(place):
    """Whether a Lands On's place names an earlier change: a Cause or a Settlement, by its report and its key."""
    return bool(place) and (place[1], (place[2] or "").split(": ", 1)[0]) in (("Causes", "Cause"), ("Settlement", "Settlement"))


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
def place_order_problems(value, settles, where, rule, known_findings=None):
    """-> [(rule, message)]: a change's Changed Place stating an order other than its lineage gives, primary where it
    names in Settles the findings its change settles, and one deeper than the place of its own change it Follows."""
    recs = [r for r in value if isinstance(r, dict)] if isinstance(value, list) else []
    by_place = {design_report_fields.place_of(r.get("Place", "")): r for r in recs}
    out = []
    for r in recs:
        at = "%s's Changed Place %s" % (where, r.get("Place", ""))
        if "Order" not in r:
            continue
        if ("Settles" in r) == ("Follows" in r):
            out.append((rule, "%s holds %s Settles and Follows, where it holds one" % (at, "both" if "Settles" in r else "neither")))
            continue
        if "Settles" in r:
            derived, why = design_report_fields.ORDERS[0], "it names the findings whose fix it is"
            out += [(rule, "%s names %s in its Settles, a finding its change does not settle" % (at, k))
                    for k in design_research_view.names_of_text(r["Settles"]) if k not in settles and (known_findings is None or k in known_findings)]
        else:
            followed = by_place.get(design_report_fields.place_of(r["Follows"]))
            seen = {id(r)}
            ancestor = followed
            while ancestor and "Follows" in ancestor and id(ancestor) not in seen:
                seen.add(id(ancestor))
                ancestor = by_place.get(design_report_fields.place_of(ancestor["Follows"]))
            if ancestor and id(ancestor) in seen and followed is not r:
                out.append((rule, "%s has circular lineage" % at))
                continue
            if followed is None or followed is r:
                out.append((rule, "%s follows %s, which is no other place of its own change" % (at, r["Follows"])))
                continue
            derived = deeper(followed.get("Order"))
            why = "it follows %s, whose order is %s" % (r["Follows"], followed.get("Order"))
        if r["Order"] != derived:
            out.append((rule, "%s states Order %s, where its lineage gives %s: %s" % (at, r["Order"], derived, why)))
    return out


# @canon-spec: specs/methodology/rule-checks/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: orders-follow-their-lineage]
def order_problems(rep, ctx, named):
    """-> [(rule, message)]: a Settlement or a Changed Place stating an order other than its lineage gives, as the
    canon has the design script work it out: a Settlement's from its own Lands On and from the Lands On of each finding
    it settles, taking the deeper. A Lands On counts only where the report it names is of the design's current major
    version, and the change it names counts for its line whatever decision settled it, so a finding
    landing on a secondary finding's fix is tertiary whatever was approved up its line."""
    out, settling, causing = [], ctx["rule"]("Settlement"), ctx["rule"]("Causes")
    reports = dict(named, **{ctx["report_rel"]: rep})

    def reading(value):
        """-> (the order a Lands On's value gives, why), or None where it names no change a report holds, its key
        reported apart."""
        place = design_report_fields.place_of(value or "")
        if not place:
            return design_report_fields.ORDERS[0], "it lands on no earlier change"
        earlier = earlier_order(place, reports) if is_change(place) else None
        if earlier is None:
            return None
        if place[0] not in ctx["counted"]:
            return design_report_fields.ORDERS[0], "it lands on %s, of no report of the design's current major version" % value
        return deeper(earlier), "it lands on %s, whose order is %s" % (value, earlier)

    for s in rep["settlements"]:
        where = "line %d, Settlement %s" % (s["_line"] + 1, s.get("Settlement", ""))
        if s.get("Order") not in design_report_fields.ORDERS:
            continue
        # the builder's reading and each writer's, the deeper deciding
        readings = [reading(s.get(design_report_fields.LANDS_ON))] + [reading(f.get(design_report_fields.LANDS_ON)) for f in design_legacy_places.findings_of(rep, s) if f.get(design_report_fields.LANDS_ON)]
        readings = [r for r in readings if r is not None]
        if not readings:
            continue
        derived, why = max(readings, key=lambda r: design_report_fields.ORDERS.index(r[0]))
        if s["Order"] != derived:
            out.append((settling, "%s states Order %s, where its lineage gives %s: %s" % (where, s["Order"], derived, why)))
    known_findings = {f.get("Finding") for f in rep["records"]["Findings"]} if design_forms.SETTLED_JUDGMENTS in ctx.get("written_before", ()) else None
    for c in rep["records"]["Causes"]:
        settles = {k for s in rep["settlements"] + ctx["judgment_settlements"]
                   if design_judgments.cause_key(s.get("Cause", ""), ctx["report_rel"]) == c.get("Cause") for k in design_judgments.settled_findings(s)}
        for change in c.get("Proposed Change") or []:
            if isinstance(change, dict):
                out += place_order_problems(change.get("Places"), settles, "Cause %s's Proposed Change" % c.get("Cause", ""), causing, known_findings)
    for s in rep["settlements"]:
        out += place_order_problems(s.get("Places"), set(design_judgments.settled_findings(s)), "Settlement %s" % s.get("Settlement", ""), settling)
    return out
