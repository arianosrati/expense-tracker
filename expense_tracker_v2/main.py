import logging
from datetime import date
from pathlib import Path

from exceptions import ExpenseError, StorageError
from models import Expense
from reports import CategoryReport, MonthlyReport, ReportResult, run_report
from services import ExpenseManager
from storage import JsonStorage
from validators import parse_positive_int, validate_text

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "expenses.json"


def configure_logging() -> None:
    logger = logging.getLogger("expense_tracker")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    try:
        handler = logging.FileHandler(BASE_DIR / "expense_tracker.log", encoding="utf-8")
    except OSError:
        handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)


def show_menu() -> None:
    print("""
===== Expense Tracker V2 =====
1. Add expense
2. Show all expenses
3. Search expenses
4. Update expense
5. Delete expense
6. Filter by category
7. Category report
8. Monthly report
9. Total expenses
0. Exit
""")


def show_expenses(expenses: list[Expense]) -> None:
    if not expenses:
        print("No expenses found.")
        return
    print(f"{'ID':<5} {'Title':<20} {'Amount':>15}  {'Category':<15} Date")
    print("-" * 75)
    for expense in expenses:
        print(expense)
    print("-" * 75)
    print(f"Total: {sum(item.amount for item in expenses):,}")


def show_report(report: ReportResult) -> None:
    print(f"===== {report.title} =====")
    if not report.rows:
        print("No matching expenses.")
    for label, amount in report.rows.items():
        print(f"{label:<20} {amount:>15,}")
    print("-" * 38)
    print(f"Total: {report.total:,}")
    print(f"Records: {report.count}")


def read_id() -> int:
    return parse_positive_int(input("Enter expense ID: "), "ID")


def add_from_input(manager: ExpenseManager) -> None:
    title = input("Enter title: ")
    amount = parse_positive_int(input("Enter amount: "), "Amount")
    category = input("Enter category: ")
    expense_date = input("Date (YYYY-MM-DD, blank = today): ").strip()
    item = manager.add_expense(title, amount, category, expense_date or None)
    print(f"Expense #{item.id} added successfully!")


def update_from_input(manager: ExpenseManager) -> None:
    expense_id = read_id()
    old = manager.get_expense(expense_id)
    print("Leave a field blank to keep its current value.")
    title = input(f"Title [{old.title}]: ").strip()
    amount_text = input(f"Amount [{old.amount}]: ").strip()
    amount = parse_positive_int(amount_text, "Amount") if amount_text else None
    category = input(f"Category [{old.category}]: ").strip()
    expense_date = input(f"Date [{old.date}]: ").strip()
    manager.update_expense(expense_id, title=title or None, amount=amount,
                           category=category or None, expense_date=expense_date or None)
    print("Expense updated successfully!")


def main() -> None:
    configure_logging()
    try:
        manager = ExpenseManager(JsonStorage(DATA_FILE))
    except StorageError as exc:
        print(f"Startup error: {exc}")
        print("Repair or back up the file before restarting. No data was overwritten.")
        return

    while True:
        try:
            show_menu()
            choice = input("Enter your choice: ").strip()
            if choice == "1":
                add_from_input(manager)
            elif choice == "2":
                show_expenses(manager.get_all_expenses())
            elif choice == "3":
                keyword = validate_text(input("Search title: "), "Search title")
                show_expenses(manager.search_expenses(keyword))
            elif choice == "4":
                update_from_input(manager)
            elif choice == "5":
                manager.delete_expense(read_id())
                print("Expense deleted successfully!")
            elif choice == "6":
                show_expenses(manager.filter_by_category(input("Enter category: ")))
            elif choice == "7":
                show_report(run_report(CategoryReport(), manager.get_all_expenses()))
            elif choice == "8":
                default_month = date.today().strftime("%Y-%m")
                month = input(f"Month (YYYY-MM) [{default_month}]: ").strip()
                show_report(run_report(MonthlyReport(month or default_month),
                                       manager.get_all_expenses()))
            elif choice == "9":
                print(f"Total expenses: {manager.calculate_total():,}")
            elif choice == "0":
                print("Goodbye! All successful changes have been saved.")
                break
            else:
                print("Invalid choice. Try again.")
        except ExpenseError as exc:
            print(f"Error: {exc}")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
