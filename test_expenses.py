# test_expenses.py
from decimal import Decimal

import pytest

from expenses import add_expense, delete_by_id

# Спосіб ізоляції даних: тести працюють зі списками витрат напряму в пам'яті,
# без звернення до реального файлу expenses.json.


def test_add_expense_success():
    expenses = [
        {
            "id": 1,
            "amount": Decimal("50.00"),
            "category": "Їжа",
            "description": "Кава",
            "date": "2026-12-01",
        }
    ]
    amount = Decimal("105.5")

    expense = add_expense(expenses, amount, "Транспорт", "Поїзд", "2026-11-05")

    assert expense == {
        "id": 2,
        "amount": amount,
        "category": "Транспорт",
        "description": "Поїзд",
        "date": "2026-11-05",
    }
    assert len(expenses) == 1  # список не змінюється


def test_add_expense_empty_expenses_list_assigns_id_one():
    amount = Decimal("105.50")

    result = add_expense([], amount, "Їжа", "Обід", "2026-12-09")

    assert result == {
        "id": 1,
        "amount": amount,
        "category": "Їжа",
        "description": "Обід",
        "date": "2026-12-09",
    }


def test_add_expenses_invalid_amount():
    with pytest.raises(ValueError, match="Сума"):
        add_expense([], Decimal("0"), "Транспорт", "Поїзд", "2026-11-05")


def test_add_expenses_empty_category():
    with pytest.raises(ValueError, match="Категорія"):
        add_expense([], Decimal("10"), " ", "Опис", "2026-11-05")


def test_delete_by_id_success():
    expenses = [
        {
            "id": 1,
            "amount": Decimal("155.00"),
            "category": "Їжа",
            "description": "Кава",
            "date": "2026-12-09",
        },
        {
            "id": 2,
            "amount": Decimal("25.50"),
            "category": "Транспорт",
            "description": "Автобус",
            "date": "2026-12-09",
        },
    ]

    updated = delete_by_id(expenses, 1)

    assert updated == [
        {
            "id": 2,
            "amount": Decimal("25.50"),
            "category": "Транспорт",
            "description": "Автобус",
            "date": "2026-12-09",
        }
    ]

    assert len(expenses) == 2  # оригінал не змінюється


def test_delete_by_id_invalid_id():
    expenses = [
        {
            "id": 1,
            "amount": Decimal("155.00"),
            "category": "Їжа",
            "description": "Кава",
            "date": "2026-12-09",
        }
    ]

    with pytest.raises(ValueError, match="не знайдено"):
        delete_by_id(expenses, 99)


def test_delete_by_id_leaves_other_records_intact():
    expenses = [
        {
            "id": 1,
            "amount": Decimal("10.00"),
            "category": "Їжа",
            "description": "Кава",
            "date": "2026-12-09",
        },
        {
            "id": 2,
            "amount": Decimal("25.50"),
            "category": "Транспорт",
            "description": "Автобус",
            "date": "2026-12-09",
        },
        {
            "id": 3,
            "amount": Decimal("120.00"),
            "category": "Продукти",
            "description": "Маркет",
            "date": "2026-12-09",
        },
    ]

    snapshot = [item.copy() for item in expenses]
    expected_others = [item.copy() for item in snapshot if item["id"] != 2]

    result = delete_by_id(expenses, 2)

    assert result == expected_others
    assert expenses == snapshot  # оригінал не змінюється
