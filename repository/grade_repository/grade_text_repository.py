from domain.gradedto import GradeDTO
from repository.grade_repository.grade_repository import GradeRepository
from repository.repository_exception import RepositoryException


class GradeTextRepository(GradeRepository):
    """
    Text-file-backed repository for GradeDTO objects with cascade-delete persistence.
    """

    def __init__(self, file_name):
        """
        Initializes a GradeTextRepository and loads existing data from the file.
        :param file_name: str, path to the text file
        """
        super().__init__()
        self.__file_name = file_name
        self.__read_from_file()

    def add(self, grade_dto):
        """
        Adds a grade in memory and persists changes to the text file.
        :param grade_dto: GradeDTO, the grade object to add
        :raises RepositoryException: if the ID already exists or a file write error occurs
        :return: None
        """
        super().add(grade_dto)
        self.__save_to_file()

    def delete_by_student(self, student_id):
        """
        Deletes all grades for a student in memory and updates the text file if any were removed.
        :param student_id: int, ID of the deleted student
        :raises RepositoryException: if a file write error occurs
        :return: int, number of deleted grades
        """
        deleted_count = super().delete_by_student(student_id)
        if deleted_count > 0:
            self.__save_to_file()
        return deleted_count

    def delete_by_discipline(self, discipline_id):
        """
        Deletes all grades for a discipline in memory and updates the text file if any were removed.
        :param discipline_id: int, ID of the deleted discipline
        :raises RepositoryException: if a file write error occurs
        :return: int, number of deleted grades
        """
        deleted_count = super().delete_by_discipline(discipline_id)
        if deleted_count > 0:
            self.__save_to_file()
        return deleted_count

    def __save_to_file(self):
        """
        Writes all stored grades to the text file in CSV format.
        :raises RepositoryException: if an OS/file error occurs while writing
        :return: None
        """
        try:
            with open(self.__file_name, "w", encoding="utf-8") as f:
                lines = [
                    f"{g.get_id()},{g.get_student_id()},{g.get_discipline_id()},{g.get_value()}\n"
                    for g in super().get_all()
                ]
                f.writelines(lines)
        except OSError as err:
            raise RepositoryException(f"File error: {err}")

    def __read_from_file(self):
        """
        Reads grades from the text file and loads them into memory.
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
                    grade = GradeDTO(
                        int(parts[0].strip()),
                        int(parts[1].strip()),
                        int(parts[2].strip()),
                        float(parts[3].strip())
                    )
                    super().add(grade)
        except FileNotFoundError:
            pass