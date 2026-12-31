"""Observation records for audit run."""


# @canon-spec: specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § An Audit Run's Own Report
def observation_records(observations):
    """-> the lines of a report's Review Observations part: each observation a record in a Finding's form, keyed by its
    place in the run, or `none`."""
    if not observations:
        return ["none"]
    lines = ["**Records:**"]
    for n, (place, text) in enumerate(observations, 1):
        said = " ".join(str(text).split())
        lines += ["  - **Finding:** observation-%d \\" % n, "    **Verdict:** review observation \\",
                  "    **Description:** %s \\" % said,
                  "    **Rationale:** A reader met it at `%s`, outside the judgments of its share." % " ".join(str(place).split())]
    return lines
