"""Reference model of the specified logic.

Specification (derived from data/original/practice-data.csv):

    output = (NOT reset) AND enable AND input_a AND input_b

Input rules (documented in docs/ASSUMPTIONS.md):
  * every input must be present (a blank value is never replaced by a default)
  * every input must be exactly "0" or "1"

Anything else is reported as INVALID with a reason code, never silently fixed.
"""

INPUT_FIELDS = ("reset", "enable", "input_a", "input_b")
VALID_BITS = ("0", "1")


def evaluate(row):
    """Evaluate one record and return a dict: status, output, reason."""
    for field in INPUT_FIELDS:
        value = row.get(field)
        if value is None or str(value).strip() == "":
            return {"status": "INVALID", "output": None,
                    "reason": "MISSING_INPUT:" + field}

    for field in INPUT_FIELDS:
        value = str(row[field]).strip()
        if value not in VALID_BITS:
            return {"status": "INVALID", "output": None,
                    "reason": "OUT_OF_RANGE:%s=%s" % (field, value)}

    reset, enable, a, b = (int(str(row[f]).strip()) for f in INPUT_FIELDS)
    output = int((not reset) and enable and a and b)
    return {"status": "OK", "output": output, "reason": ""}


def minterm_index(row):
    """Row index 0..15 using the bit order reset, enable, input_a, input_b."""
    reset, enable, a, b = (int(str(row[f]).strip()) for f in INPUT_FIELDS)
    return 8 * reset + 4 * enable + 2 * a + b
