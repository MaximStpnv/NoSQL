from app.db import students_col
from app.utils import ask_non_empty, safe_print_document


def create_student() -> None:
    student = {
        "student_id": ask_non_empty("Student ID (ST 0000000001): "),
        "full_name": ask_non_empty("ФИО: "),
        "birth_date": ask_non_empty("Дата рождения (YYYY-MM-DD): "),
        "gender": ask_non_empty("Пол (M/F): "),
    }

    existing = students_col.find_one({"student_id": student["student_id"]})
    if existing:
        print("Студент с таким student_id уже существует")
        return
    students_col.insert_one(student)
    print("Студент успешно добавлен")


def find_student_by_id() -> None:
    student_id = ask_non_empty("Введите student_id: ")
    student = students_col.find_one({"student_id": student_id})
    safe_print_document(student)


def list_all_students() -> None:
    docs = list(students_col.find({}))

    if not docs:
        print("Студенты не найдены")
        return

    for i, doc in enumerate(docs, start=1):
        print(f"\nСтудент {i}")
        safe_print_document(doc)



def delete_student() -> None:
    student_id = ask_non_empty("Введите student_id: ")
    result = students_col.delete_one({"student_id": student_id})

    if result.deleted_count == 0:
        print("Студент не найден")
        return

    print("Студент удален")