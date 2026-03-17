from typing import Optional


def ask_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Поле не может быть пустым")


def ask_int(prompt: str) -> int:
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Введите целое число")


def print_separator() -> None:
    print("\n" + "=" * 60)


def safe_print_document(doc: Optional[dict]) -> None:
    if not doc:
        print("Ничего не найдено")
        return

    for key, value in doc.items():
        if key != "_id":
            print(f"{key}: {value}")