"""Application-specific exceptions."""


class ExpenseError(Exception):
    """Base class for expected application errors."""


class ValidationError(ExpenseError):
    """Invalid user input or model data."""


class ExpenseNotFoundError(ExpenseError):
    """The requested expense does not exist."""


class StorageError(ExpenseError):
    """Persistent data could not be read or written safely."""
