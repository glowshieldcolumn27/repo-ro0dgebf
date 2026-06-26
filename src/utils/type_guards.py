"""Shared type-checking and validation guard utilities.

These helpers consolidate the repeated input-validation patterns found
across the utility modules into a single location.
"""


def require_string(value, param_name="Input"):
    """Raise TypeError if value is not a string."""
    if not isinstance(value, str):
        raise TypeError(f"{param_name} must be a string")


def require_int(value, param_name="Input"):
    """Raise TypeError if value is not an integer."""
    if not isinstance(value, int):
        raise TypeError(f"{param_name} must be an integer")


def require_non_negative_int(value, param_name="Input"):
    """Raise TypeError/ValueError if value is not a non-negative integer."""
    require_int(value, param_name)
    if value < 0:
        raise ValueError(f"{param_name} must be non-negative")


def require_positive_int(value, param_name="Input"):
    """Raise ValueError if value is not a positive integer."""
    if not isinstance(value, int) or value <= 0:
        raise ValueError(f"{param_name} must be a positive integer")


def require_non_empty(collection, param_name="Input list"):
    """Raise ValueError if a collection is empty."""
    if not collection:
        raise ValueError(f"{param_name} must not be empty")
