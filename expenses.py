# expenses.py
import json
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import TypedDict


class Expense(TypedDict):
    id: int
    amount: Decimal
    category: str
    description: str
    date: str


def load_expenses(path: Path) -> list[Expense]:
    try:
        with open(path, encoding="utf-8") as f:
            data = f.read()

            if not data.strip():
                return []

            expenses = json.loads(data)
            for expense in expenses:
                expense["amount"] = Decimal(str(expense["amount"]))
            return expenses
    except FileNotFoundError:
        return []
    except json.decoder.JSONDecodeError:
        raise


def save_expenses(expenses: list[Expense], path: Path) -> None:
    temp_path = path.with_suffix(path.suffix + ".tmp")

    try:
        with open(temp_path, "w", encoding="utf-8") as f:
            data = [
                {**expense, "amount": float(expense["amount"])} for expense in expenses
            ]
            json.dump(data, f, ensure_ascii=False, indent=4)

        os.replace(temp_path, path)
    except Exception:
        temp_path.unlink(missing_ok=True)
        raise


def add_expense(
    expenses: list[Expense], amount: Decimal, category: str, description: str, date: str
) -> Expense:
    if amount <= 0:
        raise ValueError("Сума повинна бути більшою за 0")

    if not (category := category.strip()):
        raise ValueError("Категорія не може бути порожня")

    if not (description := description.strip()):
        raise ValueError("Опис не може бути порожнім")

    try:
        date = datetime.strptime(date.strip(), "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError as error:
        raise ValueError("Некоректна дата: очікується формат YYYY-MM-DD") from error

    next_id = max((expense["id"] for expense in expenses), default=0) + 1

    return {
        "id": next_id,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date,
    }


def delete_by_id(expenses: list[Expense], expense_id: int) -> list[Expense]:
    updated = [expense for expense in expenses if expense["id"] != expense_id]
    if len(updated) == len(expenses):
        raise ValueError(f"Витрату з id={expense_id} не знайдено")
    return updated


def summarize(expenses: list[Expense]) -> tuple[Decimal, dict[str, Decimal]]:
    total = Decimal("0")
    total_by_category: dict[str, Decimal] = {}

    for expense in expenses:
        amount = expense["amount"]
        category = expense["category"].casefold()

        total += amount
        total_by_category[category] = (
            total_by_category.get(category, Decimal("0")) + amount
        )

    return total, total_by_category


def list_expenses(expenses: list[Expense]) -> list[str]:
    sorted_expenses = sorted(expenses, key=lambda e: (e["date"], e["id"]))
    return [
        f"{e['id']} | {e['date']} | {e['category']} | {e['amount']:.2f} | "
        f"{e['description']}"
        for e in sorted_expenses
    ]


def menu() -> None:
    print("=== Трекер витрат ===")
    print("1. Додати витрату")
    print("2. Показати всі витрати")
    print("3. Видалити витрату за id")
    print("4. Підсумок")
    print("5. Вихід")
    print()


def get_amount() -> Decimal | None:
    try:
        amount = Decimal(input("Введіть суму витрати: ").strip().replace(",", "."))
    except InvalidOperation:
        print("Некоректна сума. Введіть число, наприклад 120.50.")
        print()
        return None

    if not amount.is_finite() or amount <= 0:
        print("Введіть скінченне число більше за нуль.")
        print()
        return None

    return amount


def get_category() -> str | None:
    category = input("Введіть категорію витрати: ").strip()

    if not category:
        print("Ви не ввели категорію (наприклад: їжа, транспорт, дім).")
        print()
        return None

    return category


def get_description() -> str | None:
    description = input("Введіть опис витрати: ").strip()

    if not description:
        print("Ви не ввели опис витрати. Вкажіть, на що пішли гроші.")
        print()
        return None

    return description


def get_date() -> str | None:
    raw_date = input("Введіть дату (YYYY-MM-DD, Enter — сьогодні): ").strip()

    if not raw_date:
        return datetime.today().strftime("%Y-%m-%d")

    try:
        return datetime.strptime(raw_date, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        print("Некоректна дата. Введіть у форматі YYYY-MM-DD (наприклад, 2026-11-22).")
        print()
        return None


def get_id() -> int | None:
    try:
        user_id = int(input("Введіть ID витрати: ").strip())
    except ValueError:
        print("Некоректний ввід. Введіть ціле число.")
        print()
        return None

    if user_id <= 0:
        print("ID має бути додатним цілим числом.")
        print()
        return None

    return user_id


if __name__ == "__main__":
    data = [
        {
            "id": 1,
            "amount": 150.5,
            "category": "Їжа",
            "description": "Обід у кафе",
            "date": "2026-11-11",
        },
        {
            "id": 2,
            "amount": 300.0,
            "category": "Транспорт",
            "description": "Таксі",
            "date": "2026-11-12",
        },
        {
            "id": 3,
            "amount": 100.5,
            "category": "їжа",
            "description": "Закупка продуктів",
            "date": "2026-11-19",
        },
        {
            "id": 4,
            "amount": 55.3,
            "category": "Транспорт",
            "description": "Автобус",
            "date": "2026-11-11",
        },
        {
            "id": 5,
            "amount": 120.99,
            "category": "Відпочинок",
            "description": "Похід до театру",
            "date": "2026-11-19",
        },
        {
            "id": 6,
            "amount": 200.5,
            "category": "Їжа",
            "description": "Обід у ресторані",
            "date": "2026-11-11",
        },
    ]

    with open("expenses.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    with open("broken_file.json", "w", encoding="utf-8") as f:
        f.write("[id}")

    Path("empty_file.json").touch()
