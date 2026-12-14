from controller.service_exception import ServiceException
from domain.grade import Grade
from domain.gradedto import GradeDTO
from domain.leader import Leader
from domain.validators.grade_validator.grade_validator import GradeValidator
from utils.sorting import bingosort, mergesort


class GradeService:
    """
    Service class handling business logic, grade resolution, and statistical reports.
    """

    def __init__(self, student_repo, discipline_repo, grade_repo, validator=None):
        """
        Initializes a GradeService object.
        :param student_repo: StudentRepository, repository for students
        :param discipline_repo: DisciplineRepository, repository for disciplines
        :param grade_repo: GradeRepository, repository for grades (GradeDTO)
        :param validator: GradeValidator or None, optional stateless validator instance
        """
        self.__student_repo = student_repo
        self.__discipline_repo = discipline_repo
        self.__grade_repo = grade_repo
        self.__validator = validator or GradeValidator()

    def add_grade(self, grade_id, student_id, discipline_id, value):
        """
        Validates and adds a new grade for an existing student and discipline.
        :param grade_id: int, unique ID of the grade
        :param student_id: int, ID of an existing student
        :param discipline_id: int, ID of an existing discipline
        :param value: float, numeric grade value (1 <= value <= 10)
        :raises RepositoryException: if student/discipline does not exist or grade ID already exists
        :raises ValidationException: if the grade data is invalid
        :return: None
        """
        self.__student_repo.find_by_id(student_id)
        self.__discipline_repo.find_by_id(discipline_id)
        grade_dto = GradeDTO(grade_id, student_id, discipline_id, value)
        self.__validator.validate(grade_dto)
        self.__grade_repo.add(grade_dto)

    def __build_grade(self, grade_dto):
        """
        Resolves a GradeDTO into a full Grade object with its Student and Discipline entities.
        :param grade_dto: GradeDTO, DTO containing IDs and grade value
        :raises RepositoryException: if the referenced student or discipline cannot be found
        :return: Grade, the resolved Grade object
        """
        student = self.__student_repo.find_by_id(grade_dto.get_student_id())
        discipline = self.__discipline_repo.find_by_id(grade_dto.get_discipline_id())
        return Grade(grade_dto.get_id(), student, discipline, grade_dto.get_value())

    def find_grade(self, grade_id):
        """
        Searches for and returns the full Grade object with the given ID.
        :param grade_id: int, ID of the grade to find
        :raises RepositoryException: if no grade with the given ID exists
        :return: Grade, the matching Grade object
        """
        grade_dto = self.__grade_repo.find_by_id(grade_id)
        return self.__build_grade(grade_dto)

    def get_all_grades(self):
        """
        Returns all stored grades as full Grade objects.
        :return: list[Grade], list of all grades
        """
        return [self.__build_grade(dto) for dto in self.__grade_repo.get_all()]

    def get_grades_for_discipline(self, discipline_id):
        """
        Returns all grades for a specific discipline, sorted alphabetically by student name
        and then by grade value using Bingo Sort.
        :param discipline_id: int, ID of the discipline
        :raises RepositoryException: if the discipline does not exist
        :raises ServiceException: if no grades exist for the given discipline
        :return: list[Grade], sorted list of grades for the discipline
        """
        discipline = self.__discipline_repo.find_by_id(discipline_id)
        filtered = [
            grade for grade in self.get_all_grades()
            if grade.get_discipline().get_id() == discipline_id
        ]
        if not filtered:
            raise ServiceException(f"There are no grades for discipline {discipline.get_name()}!")
        return bingosort(filtered, key=lambda g: (g.get_student().get_name(), g.get_value()))

    def compute_student_average(self, student, grades):
        """
        Computes the overall average grade for a specific student.
        :param student: Student, the student whose average is calculated
        :param grades: list[Grade], list of all grades
        :return: float, the computed average grade (0.0 if the student has no grades)
        """
        student_grades = [
            grade.get_value() for grade in grades
            if grade.get_student().get_id() == student.get_id()
        ]
        return sum(student_grades) / len(student_grades) if student_grades else 0.0

    def get_top_20_percent_students(self):
        """
        Returns the top 20% of students ordered descending by their overall average grade.
        :raises ServiceException: if there are no grades or fewer than 5 students
        :return: list[Leader], top 20% students with their average grades
        """
        grades = self.get_all_grades()
        if not grades:
            raise ServiceException("No grades were found!")

        students = self.__student_repo.get_all()
        if not students:
            raise ServiceException("No students were found!")

        top_count = len(students) // 5
        if top_count < 1:
            raise ServiceException("There aren't enough students for this statistic!")

        leaders = [
            Leader(student.get_name(), self.compute_student_average(student, grades))
            for student in students
        ]
        sorted_leaders = mergesort(leaders, key=lambda l: l.get_average(), reverse=True)
        return sorted_leaders[:top_count]

    def get_students_average_over_5(self):
        """
        Returns all students whose overall average grade is greater than or equal to 5.00.
        :raises ServiceException: if no grades exist or no student has an average >= 5.00
        :return: list[Leader], students with average grade >= 5.00
        """
        grades = self.get_all_grades()
        if not grades:
            raise ServiceException("No grades were found!")

        leaders = []
        for student in self.__student_repo.get_all():
            average = self.compute_student_average(student, grades)
            if average >= 5.0:
                leaders.append(Leader(student.get_name(), average))

        if not leaders:
            raise ServiceException("There are no students with their average above 5!")
        return leaders

    def sort_grades(self):
        """
        Returns all grades sorted ascending by student name, then by discipline name.
        :return: list[Grade], sorted list of grades
        """
        grades = self.get_all_grades()
        return mergesort(
            grades,
            key=lambda g: (g.get_student().get_name(), g.get_discipline().get_name())
        )