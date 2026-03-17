import random
import time
from app.db import students_col, courses_col, grades_col
from app.main import clear_all


COURSES = [
    {"course_id": "C001", "course_name": "Databases", "credits": 5},
    {"course_id": "C002", "course_name": "Algorithms", "credits": 5},
    {"course_id": "C003", "course_name": "Algebra", "credits": 4},
    {"course_id": "C005", "course_name": "Statistics", "credits": 4},
    {"course_id": "C006", "course_name": "ML", "credits": 6},
    {"course_id": "C007", "course_name": "NoSQL", "credits": 7},
    {"course_id": "C008", "course_name": "Python", "credits": 7},
    {"course_id": "C009", "course_name": "Java", "credits": 7},
    {"course_id": "C010", "course_name": "C++", "credits": 7},
    {"course_id": "C011", "course_name": "ETL", "credits": 7},
]

def measure(func, *args, **kwargs):
    start = time.time()
    result = func(*args, **kwargs)
    end = time.time()

    duration = end - start
    print(f"\nВремя выполнения функции {func.__name__} - {round(duration, 3)} cекунд")

    return result, duration


def create_courses() -> None:
    existing_ids = {
        doc["course_id"] for doc in courses_col.find({}, {"course_id": 1, "_id": 0})
    }

    docs_to_insert = [doc for doc in COURSES if doc["course_id"] not in existing_ids]

    if docs_to_insert:
        courses_col.insert_many(docs_to_insert)

    print(f"Курсов добавлено: {len(docs_to_insert)}")


def create_students(n: int = 1000) -> None:
    existing_ids = {
        doc["student_id"] for doc in students_col.find({}, {"student_id": 1, "_id": 0})
    }

    docs_to_insert = []
    current_num = 1

    while len(docs_to_insert) < n:
        student_id = f"ST{current_num:07d}"
        current_num += 1

        if student_id in existing_ids:
            continue

        docs_to_insert.append({
            "student_id": student_id,
            "full_name": f"Student {student_id}",
            "birth_date": f"200{random.randint(0, 7)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
            "gender": random.choice(["M", "F"]),
        })

    if docs_to_insert:
        students_col.insert_many(docs_to_insert)

    print(f"Студентов добавлено: {len(docs_to_insert)}")


def create_grades() -> None:
    students = list(students_col.find({}, {"student_id": 1, "_id": 0}))

    existing_pairs = {
        (doc["student_id"], doc["course_id"])
        for doc in grades_col.find({}, {"student_id": 1, "course_id": 1, "_id": 0})
    }

    docs_to_insert = []

    for student in students:
        for course in COURSES:
            pair = (student["student_id"], course["course_id"])
            if pair in existing_pairs:
                continue

            docs_to_insert.append({
                "student_id": student["student_id"],
                "course_id": course["course_id"],
                "grade": random.randint(4, 10),
            })

    if docs_to_insert:
        grades_col.insert_many(docs_to_insert)

    print(f"Оценок добавлено: {len(docs_to_insert)}")
    

def test_read_students(n: int = 10000):
    start = time.time()

    for i in range(1, n + 1):
        student_id = f"ST{i:07d}"
        students_col.find_one({"student_id": student_id})

    end = time.time()

    duration = end - start

    print("\nТест чтения студентов")
    print("Количество запросов:", n)
    print("Время выполнения:", round(duration, 3), "сек")
    print("Запросов в секунду:", round(n / duration, 2))


def test_read_grades(n: int = 100000, max_students: int = 100000):
    start = time.time()

    total_grades = 0

    for i in range(1, n + 1):
        student_id = f"ST{i:07d}"

        grades = list(grades_col.find({"student_id": student_id}))
        total_grades += len(grades)

    end = time.time()

    duration = end - start

    print("\nТест чтения оценок")
    print("Количество запросов:", n)
    print("Всего найдено оценок:", total_grades)
    print("Время выполнения:", round(duration, 3), "сек")
    print("Запросов в секунду:", round(n / duration, 2))

if __name__ == "__main__":
    n = 100_000
    clear_all()
    #запись
    measure(create_courses)
    measure(create_students, n = n)
    measure(create_grades)
    #чтение 
    test_read_students(n)
    test_read_grades(n)