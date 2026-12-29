"""Values of for design documents."""

import record_types


def values_of(it):
    return {f["key"]: f for f in record_types.record_fields(it)}
