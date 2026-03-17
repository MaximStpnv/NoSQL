from app.utils import print_separator
from app.db import students_col, courses_col, grades_col
from app.services.students import create_student, find_student_by_id, list_all_students, delete_student
from app.services.courses import create_course, find_course_by_id, list_all_courses, delete_course
from app.services.grades import add_or_update_grade, find_grade, list_student_grades, delete_grade
from app.init_schema import init_schema


def show_menu() -> None:
    print_separator()
    print("Консольное приложение University")
    print("1. Добавить студента")
    print("2. Найти студента по student_id")
    print("3. Показать всех студентов")
    print("4. Удалить студента")
    print("5. Добавить курс")
    print("6. Найти курс")
    print("7. Показать все курсы")
    print("8. Удалить курс")
    print("9. Добавить или обновить оценку")
    print("10. Найти оценку по student_id и course_id")
    print("11. Показать все оценки студента")
    print("12. Удалить оценку")
    print("13. Очистить все таблицы")
    print("0. Выход")
    
def clear_all() -> None: 
    students_result = students_col.delete_many({})
    courses_result = courses_col.delete_many({})
    grades_result = grades_col.delete_many({})
    
    print("База данных очищена")
    print(f"Удалено студентов: {students_result.deleted_count}")
    print(f"Удалено курсов: {courses_result.deleted_count}")
    print(f"Удалено оценок: {grades_result.deleted_count}")


def run_menu() -> None:
    actions = {
        "1": create_student,
        "2": find_student_by_id,
        "3": list_all_students,
        "4": delete_student,
        "5": create_course,
        "6": find_course_by_id,
        "7": list_all_courses,
        "8": delete_course,
        "9": add_or_update_grade,
        "10": find_grade,
        "11": list_student_grades,
        "12": delete_grade,
        "13": clear_all,
    }

    while True:
        show_menu()
        choice = input("Выберите действие: ").strip()

        if choice == "0":
            print("Выход из программы")
            break

        action = actions.get(choice)
        if action is None:
            print("Некорректный пункт меню")
            continue

        print_separator()
        action()

if __name__ == '__main__':
    init_schema()
    run_menu()