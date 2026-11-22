# main.py
import json
from pathlib import Path

from expenses import load_expenses, menu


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
                pass
            case "2":
                pass
            case "3":
                pass
            case "4":
                pass
            case "5":
                print("Вихід...")
                return
            case _:
                print("Невірний вибір. Введіть число від 1 до 5.\n")


if __name__ == "__main__":
    main()
