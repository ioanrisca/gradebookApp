from random import choice

from controller.service_exception import ServiceException
from domain.student import Student
from domain.validators.student_validator.student_validator import StudentValidator
from repository.repository_exception import RepositoryException


class StudentService:
    """
    Service class handling business logic, CRUD operations, and cascade delete for Student entities.
    """

    def __init__(self, student_repo, grade_repo, validator=None):
        """
        Initializes a StudentService object.
        :param student_repo: StudentRepository, repository for student persistence
        :param grade_repo: GradeRepository, grade repository used for cascade delete
        :param validator: StudentValidator or None, optional stateless validator instance
        """
        self.__student_repo = student_repo
        self.__grade_repo = grade_repo
        self.__validator = validator or StudentValidator()

    def add_student(self, student_id, name):
        """
        Creates, validates, and adds a new student to the repository.
        :param student_id: int, unique ID of the new student
        :param name: str, name of the new student
        :raises ValidationException: if student data is invalid
        :raises RepositoryException: if a student with the same ID already exists
        :return: None
        """
        student = Student(student_id, name)
        self.__validator.validate(student)
        self.__student_repo.add(student)

    def update_student(self, student_id, name):
        """
        Validates and updates the name of an existing student by ID.
        :param student_id: int, ID of the student to update
        :param name: str, new name for the student
        :raises ValidationException: if the updated data is invalid
        :raises RepositoryException: if no student with the given ID exists
        :return: None
        """
        student = Student(student_id, name)
        self.__validator.validate(student)
        self.__student_repo.update(student)

    def delete_student(self, student_id):
        """
        Deletes the student with the given ID and cascades deletion to all their grades.
        :param student_id: int, ID of the student to delete
        :raises RepositoryException: if no student with the given ID exists
        :return: None
        """
        self.__student_repo.delete(student_id)
        self.__grade_repo.delete_by_student(student_id)

    def find_student(self, student_id):
        """
        Searches for and returns the student with the given ID.
        :param student_id: int, ID of the student to find
        :raises RepositoryException: if no student with the given ID exists
        :return: Student, the matching student object
        """
        return self.__student_repo.find_by_id(student_id)

    def generate_students(self, count):
        """
        Generates and adds a specified number of random students with unique IDs.
        :param count: int, number of students to generate (must be positive)
        :raises ServiceException: if count is less than or equal to 0
        :return: None
        """
        if count <= 0:
            raise ServiceException("Number of students to generate must be positive!")

        names = [
            "Antonio", "Denis", "Andrei", "Octavian", "Rares",
            "Stefan", "Gabi", "Luca", "Matei", "Maria"
        ]
        next_id = 1
        for _ in range(count):
            while True:
                try:
                    self.add_student(next_id, choice(names))
                    next_id += 1
                    break
                except RepositoryException:
                    next_id += 1

    def get_all_students(self):
        """
        Returns all students stored in the repository.
        :return: list[Student], list of all registered students
        """
        return self.__student_repo.get_all()