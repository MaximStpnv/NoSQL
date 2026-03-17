from app.db import courses_col
from app.utils import ask_non_empty, ask_int, safe_print_document


def create_course() -> None:
    course = {
        "course_id": ask_non_empty("Course ID: "),
        "course_name": ask_non_empty("Название курса: "),
        "credits": ask_int("Кредиты: "),
    }

    existing = courses_col.find_one({"course_id": course["course_id"]})
    if existing:
        print("Курс с таким course_id уже существует")
        return

    courses_col.insert_one(course)
    print("Курс добавлен")


def find_course_by_id() -> None:
    course_id = ask_non_empty("Введите course_id: ")
    course = courses_col.find_one({"course_id": course_id})
    safe_print_document(course)


def list_all_courses() -> None:
    docs = list(courses_col.find({}))

    if not docs:
        print("Курсы не найдены")
        return

    for i, doc in enumerate(docs, start=1):
        print(f"\nКурс {i}")
        safe_print_document(doc)


def delete_course() -> None:
    course_id = ask_non_empty("Введите course_id: ")
    result = courses_col.delete_one({"course_id": course_id})

    if result.deleted_count == 0:
        print("Курс не найден")
        return

    print("Курс удален")