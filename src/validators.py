
import re
import math
from numbers import Real
from typing import Any


EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+"
    r"@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$"
)


DEFAULT_PHONE_PATTERN = re.compile(
    r"^\+?[0-9]{10,15}$"
)


def is_missing(value: Any) -> bool:
    """
    Check whether a value is missing or empty.
    """

    if value is None:
        return True

    try:
        if bool(math.isnan(value)):
            return True
    except (TypeError, ValueError):
        pass

    if isinstance(value, str) and not value.strip():
        return True

    return False


def validate_required(value: Any) -> str | None:
    """
    Validate mandatory fields.
    """

    if is_missing(value):
        return "Field is required."

    return None


def validate_email(value: Any) -> str | None:
    """
    Validate email address format.
    """

    if is_missing(value):
        return None

    if not isinstance(value, str):
        value = str(value)

    if not EMAIL_PATTERN.fullmatch(value.strip()):
        return "Invalid email format."

    return None


def validate_phone(
    value: Any,
    pattern: str | None = None
) -> str | None:
    """
    Validate phone number using a configurable regex.
    """

    if is_missing(value):
        return None

    if not isinstance(value, str):
        value = str(value)

    try:
        phone_pattern = re.compile(pattern) if pattern else DEFAULT_PHONE_PATTERN

    except re.error:
        return "Invalid phone validation pattern."

    if not phone_pattern.fullmatch(value.strip()):
        return "Invalid phone number."

    return None


def validate_integer(value: Any) -> str | None:
    """
    Validate integer values.
    """

    if is_missing(value):
        return None

    if isinstance(value, bool):
        return "Value must be an integer."

    try:
        numeric_value = float(value)

        if not math.isfinite(numeric_value):
            return "Value must be a finite integer."

        if not numeric_value.is_integer():
            return "Value must be an integer."

    except (ValueError, TypeError):
        return "Value must be an integer."

    return None


def validate_numeric_range(
    value: Any,
    minimum: Real | None = None,
    maximum: Real | None = None
) -> str | None:
    """
    Validate numeric values against configured limits.
    """

    if is_missing(value):
        return None

    if isinstance(value, bool):
        return "Value must be numeric."

    try:
        numeric_value = float(value)

        if not math.isfinite(numeric_value):
            return "Value must be finite."

    except (ValueError, TypeError):
        return "Value must be numeric."

    if minimum is not None and numeric_value < minimum:
        return f"Value must be at least {minimum}."

    if maximum is not None and numeric_value > maximum:
        return f"Value must not exceed {maximum}."

    return None


def validate_allowed_values(
    value: Any,
    allowed_values: list
) -> str | None:
    """
    Check whether a value belongs to permitted values.
    """

    if is_missing(value):
        return None

    if value not in allowed_values:
        return (
            f"Value must be one of: "
            f"{', '.join(map(str, allowed_values))}."
        )

    return None


def validate_value(
    value: Any,
    rules: dict
) -> list[str]:
    """
    Apply all configured validation rules to a value.

    Returns:
        List of validation error messages.
    """

    errors = []

    # Mandatory field validation
    if rules.get("required", False):
        error = validate_required(value)

        if error:
            errors.append(error)

    # Skip format and type checks for missing values.
    # Required-field validation has already handled them.
    if is_missing(value):
        return errors

    value_type = rules.get("type")

    if value_type == "email":
        error = validate_email(value)

        if error:
            errors.append(error)

    elif value_type == "phone":
        error = validate_phone(
            value,
            rules.get("pattern")
        )

        if error:
            errors.append(error)

    elif value_type == "integer":
        error = validate_integer(value)

        if error:
            errors.append(error)

    elif value_type == "numeric":
        error = validate_numeric_range(
            value,
            rules.get("min"),
            rules.get("max")
        )

        if error:
            errors.append(error)

    if value_type == "integer":
        error = validate_numeric_range(
            value,
            rules.get("min"),
            rules.get("max")
        )

        if error:
            errors.append(error)

    # Allowed values validation
    if "allowed_values" in rules:
        error = validate_allowed_values(
            value,
            rules["allowed_values"]
        )

        if error:
            errors.append(error)

    return errors
