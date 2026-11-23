# main.py
import json
from pathlib import Path

from expenses import (
    Expense,
    add_expense,
    delete_by_id,
    get_amount,
    get_category,
    get_date,
    get_description,
    get_id,
    list_expenses,
    load_expenses,
    menu,
    save_expenses,
    summarize,
)


def handle_add(expenses: list[Expense], path: Path) -> None:
    amount = get_amount()
    if amount is None:
        return

    category = get_category()
    if category is None:
        return

    description = get_description()
    if description is None:
        return

    date = get_date()
    if date is None:
        return

    try:
        expense = add_expense(expenses, amount, category, description, date)
    except ValueError as error:
        print(f"{error}\n")
    else:
        expenses.append(expense)
        save_expenses(expenses, path)
        print("Витрату додано до списку...\n")


def handle_show(expenses: list[Expense]) -> None:
    if not expenses:
        print("Список витрат порожній.\n")
        return

    list_expenses_str = list_expenses(expenses)
    for expense_str in list_expenses_str:
        print(expense_str)
    print()


def handle_delete(expenses: list[Expense], path: Path) -> list[Expense]:
    expense_id = get_id()
    if expense_id is None:
        return expenses

    try:
        updated_expenses = delete_by_id(expenses, expense_id)
    except ValueError as error:
        print(f"{error}\n")
        return expenses

    save_expenses(updated_expenses, path)
    print("Витрату видалено зі списку...\n")

    return updated_expenses


def handle_summarize(expenses: list[Expense]) -> None:
    total, total_by_category = summarize(expenses)

    for category, amount in sorted(total_by_category.items(), key=lambda i: -i[1]):
        print(f"Витрати за категорією '{category.upper()}': {amount:.2f}")
    print(f"Загальна сума витрат: {total:.2f}\n")


def main() -> None:
    path = Path("expenses.json")
    try:
        expenses = load_expenses(path)
    except json.JSONDecodeError:
        print(
            f"Не вдалося прочитати '{path}': файл пошкоджений або має "
            "неправильний формат JSON."
        )
        return

    while True:
        menu()
        choice = input("Оберіть дію (1-5): ").strip()

        match choice:
            case "1":
                handle_add(expenses, path)
            case "2":
                handle_show(expenses)
            case "3":
                expenses = handle_delete(expenses, path)
            case "4":
                handle_summarize(expenses)
            case "5":
                print("Вихід...")
                return
            case _:
                print("Невірний вибір. Введіть число від 1 до 5.\n")


if __name__ == "__main__":
    main()
