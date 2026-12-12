"""Validation helpers for expense fields and report periods."""

from datetime import date

from exceptions import ValidationError


def validate_text(value: str, field: str) -> str:
    """Strip surrounding whitespace and reject empty or non-text values."""
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{field} cannot be empty and must be text.")
    return value.strip()


def validate_positive_int(value: int, field: str) -> int:
    # Require an exact int; bool and other subclasses are not accepted.
    """Require a positive integer, excluding booleans and integer subclasses."""
    if type(value) is not int or value <= 0:  # pylint: disable=unidiomatic-typecheck
        raise ValidationError(f"{field} must be a positive whole number.")
    return value


def parse_positive_int(value: str, field: str) -> int:
    """Convert text to an integer and validate its value."""
    try:
        number = int(value.strip())
    except ValueError as exc:
        raise ValidationError(f"{field} must be a whole number.") from exc
    return validate_positive_int(number, field)


def validate_date(value: str) -> str:
    """Require a valid date in canonical YYYY-MM-DD format."""
    if not isinstance(value, str):
        raise ValidationError("Date must use YYYY-MM-DD.")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValidationError("Date must use YYYY-MM-DD and be valid.") from exc
    if parsed.isoformat() != value:
        raise ValidationError("Date must use YYYY-MM-DD.")
    return value


def validate_month(value: str) -> str:
    """Require a valid calendar month in YYYY-MM format."""
    message = "Month must use YYYY-MM and be valid."

    if not isinstance(value, str):
        raise ValidationError(message)

    try:
        validate_date(value + "-01")
    except ValidationError as exc:
        raise ValidationError(message) from exc

    return value
