from domain.discipline import Discipline
from repository.discipline_repository.discipline_repository import DisciplineRepository
from repository.repository_exception import RepositoryException


class DisciplineTextRepository(DisciplineRepository):
    """
    Text-file-backed repository for Discipline objects.
    Extends DisciplineRepository with CSV file persistence.
    """

    def __init__(self, file_name):
        """
        Initializes a DisciplineTextRepository and loads existing data from the file.
        :param file_name: str, path to the text file
        """
        super().__init__()
        self.__file_name = file_name
        self.__read_from_file()

    def add(self, discipline):
        """
        Adds a discipline in memory and persists changes to the text file.
        :param discipline: Discipline, the discipline object to add
        :raises RepositoryException: if the ID already exists or a file write error occurs
        :return: None
        """
        super().add(discipline)
        self.__save_to_file()

    def update(self, discipline):
        """
        Updates a discipline in memory and persists changes to the text file.
        :param discipline: Discipline, object containing the updated data
        :raises RepositoryException: if the discipline is not found or a file write error occurs
        :return: None
        """
        super().update(discipline)
        self.__save_to_file()

    def delete(self, discipline_id):
        """
        Deletes a discipline from memory and persists changes to the text file.
        :param discipline_id: int, ID of the discipline to delete
        :raises RepositoryException: if the discipline is not found or a file write error occurs
        :return: None
        """
        super().delete(discipline_id)
        self.__save_to_file()

    def __save_to_file(self):
        """
        Writes all stored disciplines to the text file in CSV format.
        :raises RepositoryException: if an OS/file error occurs while writing
        :return: None
        """
        try:
            with open(self.__file_name, "w", encoding="utf-8") as f:
                lines = [
                    f"{d.get_id()},{d.get_name()},{d.get_teacher()}\n"
                    for d in super().get_all()
                ]
                f.writelines(lines)
        except OSError as err:
            raise RepositoryException(f"File error: {err}")

    def __read_from_file(self):
        """
        Reads disciplines from the text file and loads them into memory.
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
                    discipline = Discipline(int(parts[0].strip()), parts[1].strip(), parts[2].strip())
                    super().add(discipline)
        except FileNotFoundError:
            pass