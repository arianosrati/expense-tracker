from datetime import date

from decorators import log_operation
from exceptions import ExpenseNotFoundError
from models import Expense
from storage import JsonStorage
from validators import validate_text


class ExpenseManager:
    """Business operations independent of input() and print()."""

    def __init__(self, storage: JsonStorage):
        self._storage = storage
        self._expenses = storage.load()
        self._next_id = max((item.id for item in self._expenses), default=0) + 1

    def _commit(self, expenses: list[Expense]) -> None:
        # If saving fails, the current in-memory list stays unchanged.
        self._storage.save(expenses)
        self._expenses = expenses

    def get_all_expenses(self) -> list[Expense]:
        return self._expenses.copy()

    def get_expense(self, expense_id: int) -> Expense:
        for item in self._expenses:
            if item.id == expense_id:
                return item
        raise ExpenseNotFoundError(f"Expense #{expense_id} not found.")

    @log_operation
    def add_expense(self, title: str, amount: int, category: str,
                    expense_date: str | None = None) -> Expense:
        if expense_date is None:
            expense_date = date.today().isoformat()
        item = Expense(self._next_id, title, amount, category, expense_date)
        self._commit([*self._expenses, item])
        self._next_id += 1
        return item

    @log_operation
    def delete_expense(self, expense_id: int) -> None:
        self.get_expense(expense_id)
        self._commit([item for item in self._expenses if item.id != expense_id])

    @log_operation
    def update_expense(self, expense_id: int, *, title: str | None = None,
                       amount: int | None = None, category: str | None = None,
                       expense_date: str | None = None) -> Expense:
        old = self.get_expense(expense_id)
        new = Expense(old.id,
                      old.title if title is None else title,
                      old.amount if amount is None else amount,
                      old.category if category is None else category,
                      old.date if expense_date is None else expense_date)
        self._commit([new if item.id == expense_id else item
                      for item in self._expenses])
        return new

    def search_expenses(self, title: str) -> list[Expense]:
        keyword = validate_text(title, "Search title").casefold()
        return [item for item in self._expenses if keyword in item.title.casefold()]

    def filter_by_category(self, category: str) -> list[Expense]:
        key = validate_text(category, "Category").casefold()
        return [item for item in self._expenses if item.category.casefold() == key]

    def calculate_total(self) -> int:
        return sum(item.amount for item in self._expenses)
