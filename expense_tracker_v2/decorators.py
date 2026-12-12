import logging
from functools import wraps

from exceptions import ExpenseError

logger = logging.getLogger("expense_tracker")


def log_operation(func):
    """Log operation names and status, not personal expense details."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
        except ExpenseError:
            logger.warning("%s failed", func.__name__)
            raise
        else:
            logger.info("%s succeeded", func.__name__)
            return result
    return wrapper
