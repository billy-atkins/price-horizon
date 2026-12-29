"""Require for design documents."""


# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: fixes-on-their-authority]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: observations-sifted]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: report-in-its-form]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: searches-cover-their-matches]
# @canon-spec specs/methodology/working-files/checks-report/parts-of-a-checks-report.md § Parts of a Check's Report § Script Checks [Name: settlements-justified]
# @canon-spec specs/methodology/working-files/design-document/design-documents-checks.md § A Design Document's Checks
# @canon-spec specs/methodology/working-files/kept-observation.md § Kept Observation § Script Checks [Name: kept-observations-in-their-form]
def require(out, where, rec, key, required, condition):
    """Holds a field its condition requires to the record, and one its condition does not give out of it."""
    if required and key not in rec:
        out.append("%s holds no %s, which its form requires %s" % (where, key, condition))
    elif not required and key in rec:
        out.append("%s holds a %s, which its form gives it only %s" % (where, key, condition))
