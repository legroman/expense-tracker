# expenses.py
import json
import os
from decimal import Decimal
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

            return json.loads(data, parse_float=Decimal)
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


if __name__ == "__main__":
    data = [
        {
            "id": 1,
            "amount": 150.50,
            "category": "Їжа",
            "description": "Обід у кафе",
            "date": "2026-11-15",
        },
        {
            "id": 2,
            "amount": 19.99,
            "category": "Транспорт",
            "description": "Таксі",
            "date": "2026-11-16",
        },
    ]

    with open("expenses.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    with open("broken_file.json", "w", encoding="utf-8") as f:
        f.write("[id}")

    Path("empty_file.json").touch()
