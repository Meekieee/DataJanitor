"""Value helpers that avoid pandas-specific type and missing-value APIs."""
import math
import numbers

def is_missing(value):
    """Return True for common missing scalar values (None, NaN, pandas NA/NaT)."""
    if value is None:
        return True
    if type(value).__name__ in {"NAType", "NaTType"}:
        return True
    if isinstance(value, numbers.Real) and not isinstance(value, bool):
        try:
            return math.isnan(value)
        except (TypeError, ValueError):
            return False
    return False


def is_numeric(value):
    """Return True for real numeric values, excluding booleans and missing data."""
    return (not is_missing(value) and isinstance(value, numbers.Real)
            and not isinstance(value, bool))

def values_equal(left, right):
    """Compare scalar values while treating two missing values as equal."""
    if is_missing(left) and is_missing(right):
        return True
    try:
        result = left == right
        return bool(result)
    except (TypeError, ValueError):
        return False

def normalized_value(value, strip_strings=False):
    """Create a hashable comparison value for duplicate/history matching."""
    if is_missing(value):
        return ("__DATAJANITOR_MISSING__",)
    if strip_strings and isinstance(value, str):
        value = value.strip()
    try:
        hash(value)
        return value
    except TypeError:
        return repr(value)
