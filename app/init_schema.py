from app.db import db, students_col, courses_col, grades_col


def init_schema() -> None:
    existing_collections = db.list_collection_names()

    if "students" not in existing_collections:
        db.create_collection("students")

    if "courses" not in existing_collections:
        db.create_collection("courses")

    if "grades" not in existing_collections:
        db.create_collection("grades")

    
    grades_col.create_index(
        [("student_id", 1), ("course_id", 1)],
        unique=True,
    )
    
    grades_col.create_index("student_id")
    grades_col.create_index("course_id")

    print("Схема базы данных проверена и готова к работе")
    