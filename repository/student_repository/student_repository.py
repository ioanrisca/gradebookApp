from repository.repository_exception import RepositoryException


class StudentRepository:
    """
    In-memory dictionary-backed repository for managing Student objects in O(1) time.
    """

    def __init__(self):
        """
        Initializes a StudentRepository with an empty dictionary of students.
        """
        self.__students = {}

    def add(self, student):
        """
        Adds a student to the repository if their ID does not already exist.
        :param student: Student, the student object to add
        :raises RepositoryException: if a student with the same ID already exists
        :return: None
        """
        if student.get_id() in self.__students:
            raise RepositoryException(f"Student with ID {student.get_id()} already exists!")
        self.__students[student.get_id()] = student

    def find_by_id(self, student_id):
        """
        Searches for and returns the student with the given ID.
        :param student_id: int, ID of the student to find
        :raises RepositoryException: if no student with the given ID exists
        :return: Student, the matching student object
        """
        if student_id not in self.__students:
            raise RepositoryException(f"Student with ID {student_id} not found!")
        return self.__students[student_id]

    def get_all(self):
        """
        Returns a list of all stored students.
        :return: list[Student], list of all registered students
        """
        return list(self.__students.values())

    def update(self, student):
        """
        Updates the name of the student matching the given object's ID.
        :param student: Student, object containing the updated data
        :raises RepositoryException: if no student with the given ID exists
        :return: None
        """
        if student.get_id() not in self.__students:
            raise RepositoryException(f"Student with ID {student.get_id()} not found!")
        self.__students[student.get_id()].set_name(student.get_name())

    def delete(self, student_id):
        """
        Deletes the student with the specified ID from the repository.
        :param student_id: int, ID of the student to delete
        :raises RepositoryException: if no student with the given ID exists
        :return: None
        """
        if student_id not in self.__students:
            raise RepositoryException(f"Student with ID {student_id} not found!")
        del self.__students[student_id]

    def __len__(self):
        """
        Returns the total number of stored students.
        :return: int, number of students
        """
        return len(self.__students)