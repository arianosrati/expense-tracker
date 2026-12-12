"""Manage expenses from the terminal."""


def read_positive_int(prompt):
    while True:
        text = input(prompt).strip()
        if text.isdecimal() and len(text) <= 18:
            number = int(text)
            if number > 0:
                return number
        print("Enter a positive whole number (up to 18 digits).")


def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")


def add_expense(expenses, expense_id, title, amount, category):
    expense = {
        "id": expense_id,
        "title": title,
        "amount": amount,
        "category": category,
    }
    expenses.append(expense)
    return expense


def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total


def show_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print(f"{'ID':<5} {'Title':<20} {'Amount':>20}  Category")
    print("-" * 65)
    for expense in expenses:
        print(f"{expense['id']:<5} {expense['title']:<20} "
              f"{expense['amount']:>20,}  {expense['category']}")
    print("-" * 65)
    print(f"Total: {calculate_total(expenses):,}")


def search_expenses(expenses, keyword):
    results = []
    for expense in expenses:
        if keyword.casefold() in expense["title"].casefold():
            results.append(expense)
    return results


def filter_by_category(expenses, category):
    results = []
    for expense in expenses:
        if expense["category"].casefold() == category.casefold():
            results.append(expense)
    return results


def delete_expense(expenses, expense_id):
    for index, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            del expenses[index]
            return True
    return False


def show_menu():
    print("""
===== Expense Tracker V1 =====
1. Add expense
2. Show expenses
3. Search expenses
4. Delete expense
5. Total expenses
6. Filter by category
0. Exit
""")


def main():
    expenses = []
    next_id = 1
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            title = read_text("Enter title: ")
            amount = read_positive_int("Enter amount: ")
            category = read_text("Enter category: ")
            add_expense(expenses, next_id, title, amount, category)
            next_id += 1
            print("Expense added successfully!")
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            keyword = read_text("Search title: ")
            show_expenses(search_expenses(expenses, keyword))
        elif choice == "4":
            expense_id = read_positive_int("Enter expense ID: ")
            if delete_expense(expenses, expense_id):
                print("Expense deleted successfully!")
            else:
                print("Expense not found.")
        elif choice == "5":
            print(f"Total expenses: {calculate_total(expenses):,}")
        elif choice == "6":
            category = read_text("Enter category: ")
            show_expenses(filter_by_category(expenses, category))
        elif choice == "0":
            print("Goodbye! Data is not saved in V1.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
