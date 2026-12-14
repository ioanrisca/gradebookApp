from domain.student import Student
from repository.repository_exception import RepositoryException
from repository.student_repository.student_repository import StudentRepository


class StudentTextRepository(StudentRepository):
    """
    Text-file-backed repository for Student objects.
    Extends StudentRepository with CSV file persistence.
    """

    def __init__(self, file_name):
        """
        Initializes a StudentTextRepository and loads existing data from the file.
        :param file_name: str, path to the text file
        """
        super().__init__()
        self.__file_name = file_name
        self.__read_from_file()

    def add(self, student):
        """
        Adds a student in memory and persists changes to the text file.
        :param student: Student, the student object to add
        :raises RepositoryException: if the ID already exists or a file write error occurs
        :return: None
        """
        super().add(student)
        self.__save_to_file()

    def update(self, student):
        """
        Updates a student in memory and persists changes to the text file.
        :param student: Student, object containing the updated data
        :raises RepositoryException: if the student is not found or a file write error occurs
        :return: None
        """
        super().update(student)
        self.__save_to_file()

    def delete(self, student_id):
        """
        Deletes a student from memory and persists changes to the text file.
        :param student_id: int, ID of the student to delete
        :raises RepositoryException: if the student is not found or a file write error occurs
        :return: None
        """
        super().delete(student_id)
        self.__save_to_file()

    def __save_to_file(self):
        """
        Writes all stored students to the text file in CSV format.
        :raises RepositoryException: if an OS/file error occurs while writing
        :return: None
        """
        try:
            with open(self.__file_name, "w", encoding="utf-8") as f:
                lines = [
                    f"{student.get_id()},{student.get_name()}\n"
                    for student in super().get_all()
                ]
                f.writelines(lines)
        except OSError as err:
            raise RepositoryException(f"File error: {err}")

    def __read_from_file(self):
        """
        Reads students from the text file and loads them into memory.
        Ignores empty lines and does not raise an error if the file does not exist yet.
        :return: None
        """
        try:
            with open(self.__file_name, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    parts = line.split(",")
                    student = Student(int(parts[0].strip()), parts[1].strip())
                    super().add(student)
        except FileNotFoundError:
            pass