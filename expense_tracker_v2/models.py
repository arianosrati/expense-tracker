from typing import Any

from exceptions import ValidationError
from validators import validate_date, validate_positive_int, validate_text


class Expense:
    """Read-only public properties; updates create a validated replacement."""

    def __init__(self, expense_id: int, title: str, amount: int,
                 category: str, date: str):
        self._id = validate_positive_int(expense_id, "ID")
        self._title = validate_text(title, "Title")
        self._amount = validate_positive_int(amount, "Amount")
        self._category = validate_text(category, "Category")
        self._date = validate_date(date)

    @property
    def id(self) -> int:
        return self._id

    @property
    def title(self) -> str:
        return self._title

    @property
    def amount(self) -> int:
        return self._amount

    @property
    def category(self) -> str:
        return self._category

    @property
    def date(self) -> str:
        return self._date

    def __str__(self) -> str:
        return (f"{self.id:<5} {self.title:<20} {self.amount:>15,}  "
                f"{self.category:<15} {self.date}")

    def to_dict(self) -> dict[str, Any]:
        return {"id": self.id, "title": self.title, "amount": self.amount,
                "category": self.category, "date": self.date}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Expense":
        if not isinstance(data, dict):
            raise ValidationError("An expense must be a JSON object.")
        try:
            return cls(data["id"], data["title"], data["amount"],
                       data["category"], data["date"])
        except KeyError as exc:
            raise ValidationError(f"Missing expense field: {exc.args[0]}") from exc
