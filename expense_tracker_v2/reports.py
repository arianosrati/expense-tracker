from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Sequence

from models import Expense
from validators import validate_month


@dataclass
class ReportResult:
    title: str
    rows: dict[str, int]
    total: int
    count: int


class Report(ABC):
    @abstractmethod
    def generate(self, expenses: Sequence[Expense]) -> ReportResult:
        raise NotImplementedError


class CategoryReport(Report):
    def generate(self, expenses: Sequence[Expense]) -> ReportResult:
        totals: dict[str, int] = {}
        for item in expenses:
            key = item.category.casefold()
            totals[key] = totals.get(key, 0) + item.amount
        return ReportResult("Category Report", dict(sorted(totals.items())),
                            sum(totals.values()), len(expenses))


class MonthlyReport(Report):
    def __init__(self, month: str):
        self.month = validate_month(month)

    def generate(self, expenses: Sequence[Expense]) -> ReportResult:
        selected = [item for item in expenses if item.date[:7] == self.month]
        grouped = CategoryReport().generate(selected)
        return ReportResult(f"Monthly Report ({self.month})", grouped.rows,
                            grouped.total, grouped.count)


def run_report(report: Report, expenses: Sequence[Expense]) -> ReportResult:
    return report.generate(expenses)
