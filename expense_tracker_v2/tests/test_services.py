"""Tests for expense operations and report generation."""

import logging
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from exceptions import ExpenseNotFoundError, StorageError, ValidationError
from models import Expense
from reports import CategoryReport, MonthlyReport, Report, ReportResult, run_report
from services import ExpenseManager
from storage import JsonStorage


class ExpenseManagerTests(unittest.TestCase):
    """Check expense operations against temporary JSON storage."""
    def setUp(self):
        """Prepare isolated data for each test."""
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.storage = JsonStorage(Path(self.temp.name) / "expenses.json")
        self.manager = ExpenseManager(self.storage)
        logging.getLogger("expense_tracker").addHandler(logging.NullHandler())

    def add_sample(self):
        """Create a sample expense in the temporary store."""
        return self.manager.add_expense("Coffee", 80_000, "Food", "2026-01-15")

    def test_add_and_reload(self):
        """Verify a saved expense survives a fresh manager instance."""
        item = self.add_sample()
        reloaded = ExpenseManager(self.storage)
        self.assertEqual(reloaded.get_expense(item.id).to_dict(), item.to_dict())

    def test_invalid_amount(self):
        """Reject unsupported amounts without adding an expense."""
        for amount in (0, -1, "abc", 1.5, True):
            with self.subTest(amount=amount), self.assertRaises(ValidationError):
                self.manager.add_expense("Coffee", amount, "Food")  # type: ignore[arg-type]
        self.assertEqual(self.manager.get_all_expenses(), [])

    def test_empty_title_or_category(self):
        """Reject blank titles and categories."""
        for title, category in (("  ", "Food"), ("Coffee", "")):
            with self.subTest(title=title, category=category), self.assertRaises(ValidationError):
                self.manager.add_expense(title, 100, category)

    def test_invalid_date(self):
        """Reject impossible calendar dates."""
        with self.assertRaises(ValidationError):
            self.manager.add_expense("Coffee", 100, "Food", "2026-02-30")

    def test_search_and_filter_case_insensitive(self):
        """Match titles and categories regardless of case."""
        item = self.add_sample()
        self.assertEqual(self.manager.search_expenses("OFF"), [item])
        self.assertEqual(self.manager.filter_by_category("food"), [item])
        self.assertEqual(self.manager.search_expenses("missing"), [])

    def test_update_persists(self):
        """Persist edited fields while preserving unchanged values."""
        item = self.add_sample()
        updated = self.manager.update_expense(item.id, amount=90_000, title="Tea")
        self.assertEqual(updated.category, "Food")
        self.assertEqual(ExpenseManager(self.storage).get_expense(item.id).amount, 90_000)
        self.assertEqual(updated.title, "Tea")

    def test_invalid_update_leaves_original(self):
        """Preserve both stored and in-memory values after invalid edits."""
        item = self.add_sample()
        with self.assertRaises(ValidationError):
            self.manager.update_expense(item.id, amount=-1)
        self.assertEqual(self.manager.get_expense(item.id).amount, 80_000)
        self.assertEqual(self.storage.load()[0].amount, 80_000)

    def test_delete_persists(self):
        """Keep a deleted expense absent after reloading."""
        item = self.add_sample()
        self.manager.delete_expense(item.id)
        self.assertEqual(ExpenseManager(self.storage).get_all_expenses(), [])

    def test_missing_id(self):
        """Raise a domain error when an expense ID does not exist."""
        with self.assertRaises(ExpenseNotFoundError):
            self.manager.delete_expense(999)
        with self.assertRaises(ExpenseNotFoundError):
            self.manager.update_expense(999, title="New")

    def test_total_empty_and_populated(self):
        """Calculate totals for empty and populated expense lists."""
        self.assertEqual(self.manager.calculate_total(), 0)
        self.add_sample()
        self.manager.add_expense("Taxi", 120_000, "Transport")
        self.assertEqual(self.manager.calculate_total(), 200_000)

    def test_save_failure_does_not_change_state(self):
        """Preserve existing data when saving fails."""
        item = self.add_sample()
        with patch.object(self.storage, "save", side_effect=StorageError("Write failed")):
            with self.assertRaises(StorageError):
                self.manager.delete_expense(item.id)
        self.assertEqual(self.manager.get_all_expenses(), [item])
        self.assertEqual(self.storage.load()[0].id, item.id)

    def test_id_not_duplicated_after_reload(self):
        """Assign a new ID above the existing ID after reloading."""
        first = self.add_sample()
        other = ExpenseManager(self.storage).add_expense("Tea", 10, "Food")
        self.assertGreater(other.id, first.id)


class ReportTests(unittest.TestCase):
    """Check report totals, input validation, and extensibility."""
    def setUp(self):
        """Prepare isolated data for each test."""
        self.expenses = [Expense(1, "Coffee", 80, "Food", "2026-01-15"),
                         Expense(2, "Tea", 20, "food", "2026-02-10"),
                         Expense(3, "Taxi", 120, "Transport", "2026-01-20")]

    def test_category_report(self):
        """Group expenses by case-insensitive category."""
        result = run_report(CategoryReport(), self.expenses)
        self.assertEqual(result.rows, {"food": 100, "transport": 120})
        self.assertEqual((result.total, result.count), (220, 3))

    def test_monthly_report(self):
        """Include only expenses from the requested month."""
        result = run_report(MonthlyReport("2026-01"), self.expenses)
        self.assertEqual(result.rows, {"food": 80, "transport": 120})
        self.assertEqual((result.total, result.count), (200, 2))

    def test_invalid_month(self):
        """Reject malformed months with a month-specific error."""
        for month in ("2026-13", "2026-00", "2026-2", "2026-12-01", "", None):
            with self.subTest(month=month):
                with self.assertRaisesRegex(
                    ValidationError, r"^Month must use YYYY-MM and be valid\.$"
                ):
                    MonthlyReport(month)  # type: ignore[arg-type]

    def test_empty_report(self):
        """Return zero totals for an empty expense list."""
        result = run_report(CategoryReport(), [])
        self.assertEqual((result.rows, result.total, result.count), ({}, 0, 0))

    def test_new_report_without_changing_runner(self):
        """Run a new report type through the existing report interface."""
        class CountReport(Report):
            """Minimal report used to exercise the extension interface."""
            def generate(self, expenses):
                """Return the number of expenses supplied to the report."""
                return ReportResult("Count", {}, 0, len(expenses))
        self.assertEqual(run_report(CountReport(), self.expenses).count, 3)
