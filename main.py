from controller.discipline_service.discipline_service import DisciplineService
from controller.grade_service.grade_service import GradeService
from controller.student_service.student_service import StudentService
from repository.discipline_repository.discipline_repository import DisciplineRepository
from repository.discipline_repository.discipline_text_repository import DisciplineTextRepository
from repository.grade_repository.grade_repository import GradeRepository
from repository.grade_repository.grade_text_repository import GradeTextRepository
from repository.student_repository.student_repository import StudentRepository
from repository.student_repository.student_text_repository import StudentTextRepository
from ui.ui import UI


def main():
    """
    Entry point of the Catalog application.
    Initializes repositories, injects grade_repo into StudentService and DisciplineService
    for cascade delete support, and launches the console UI.
    :return: None
    """
    mode = "text"
    if mode == "memory":
        repo_stud = StudentRepository()
        repo_disc = DisciplineRepository()
        repo_grade = GradeRepository()
    else:
        repo_stud = StudentTextRepository("student.txt")
        repo_disc = DisciplineTextRepository("discipline.txt")
        repo_grade = GradeTextRepository("grade.txt")

    service_stud = StudentService(repo_stud, repo_grade)
    service_disc = DisciplineService(repo_disc, repo_grade)
    service_grade = GradeService(repo_stud, repo_disc, repo_grade)

    ui = UI(service_stud, service_disc, service_grade)
    ui.start()


if __name__ == '__main__':
    main()