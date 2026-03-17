from app.db import grades_col, students_col, courses_col
from app.utils import ask_non_empty, ask_int, safe_print_document


def add_or_update_grade() -> None:
    student_id = ask_non_empty("Student ID: ")
    course_id = ask_non_empty("Course ID: ")
    grade = ask_int("Оценка: ")

    student_exists = students_col.find_one({"student_id": student_id})
    course_exists = courses_col.find_one({"course_id": course_id})

    if not student_exists:
        print("Студент не найден")
        return

    if not course_exists:
        print("Курс не найден")
        return

    grades_col.update_one(
        {"student_id": student_id, "course_id": course_id},
        {"$set": {"grade": grade}},
        upsert=True,
    )

    print("Оценка сохранена")


def find_grade() -> None:
    student_id = ask_non_empty("Student ID: ")
    course_id = ask_non_empty("Course ID: ")

    doc = grades_col.find_one({
        "student_id": student_id,
        "course_id": course_id,
    })

    safe_print_document(doc)


def list_student_grades() -> None:
    student_id = ask_non_empty("Введите student_id: ")
    docs = list(grades_col.find({"student_id": student_id}))

    if not docs:
        print("Оценки не найдены")
        return

    for i, doc in enumerate(docs, start=1):
        print(f"\nОценка {i}")
        safe_print_document(doc)


def delete_grade() -> None:
    student_id = ask_non_empty("Student ID: ")
    course_id = ask_non_empty("Course ID: ")

    result = grades_col.delete_one({
        "student_id": student_id,
        "course_id": course_id,
    })

    if result.deleted_count == 0:
        print("Оценка не найдена")
        return

    print("Оценка удалена")