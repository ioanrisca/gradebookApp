from domain.discipline import Discipline
from domain.validators.discipline_validator.discipline_validator import DisciplineValidator


class DisciplineService:
    """
    Service class handling business logic, CRUD operations, and cascade delete for Discipline entities.
    """

    def __init__(self, discipline_repo, grade_repo, validator=None):
        """
        Initializes a DisciplineService object.
        :param discipline_repo: DisciplineRepository, repository for discipline persistence
        :param grade_repo: GradeRepository, grade repository used for cascade delete
        :param validator: DisciplineValidator or None, optional stateless validator instance
        """
        self.__discipline_repo = discipline_repo
        self.__grade_repo = grade_repo
        self.__validator = validator or DisciplineValidator()

    def add_discipline(self, discipline_id, name, teacher):
        """
        Creates, validates, and adds a new discipline to the repository.
        :param discipline_id: int, unique ID of the new discipline
        :param name: str, name of the new discipline
        :param teacher: str, name of the teacher
        :raises ValidationException: if discipline data is invalid
        :raises RepositoryException: if a discipline with the same ID already exists
        :return: None
        """
        discipline = Discipline(discipline_id, name, teacher)
        self.__validator.validate(discipline)
        self.__discipline_repo.add(discipline)

    def update_discipline(self, discipline_id, name, teacher):
        """
        Validates and updates the name and teacher of an existing discipline by ID.
        :param discipline_id: int, ID of the discipline to update
        :param name: str, new discipline name
        :param teacher: str, new teacher name
        :raises ValidationException: if the updated data is invalid
        :raises RepositoryException: if no discipline with the given ID exists
        :return: None
        """
        discipline = Discipline(discipline_id, name, teacher)
        self.__validator.validate(discipline)
        self.__discipline_repo.update(discipline)

    def delete_discipline(self, discipline_id):
        """
        Deletes the discipline with the given ID and cascades deletion to all its grades.
        :param discipline_id: int, ID of the discipline to delete
        :raises RepositoryException: if no discipline with the given ID exists
        :return: None
        """
        self.__discipline_repo.delete(discipline_id)
        self.__grade_repo.delete_by_discipline(discipline_id)

    def find_discipline(self, discipline_id):
        """
        Searches for and returns the discipline with the given ID.
        :param discipline_id: int, ID of the discipline to find
        :raises RepositoryException: if no discipline with the given ID exists
        :return: Discipline, the matching discipline object
        """
        return self.__discipline_repo.find_by_id(discipline_id)

    def get_all_disciplines(self):
        """
        Returns all disciplines stored in the repository.
        :return: list[Discipline], list of all registered disciplines
        """
        return self.__discipline_repo.get_all()