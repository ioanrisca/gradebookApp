from repository.repository_exception import RepositoryException


class DisciplineRepository:
    """
    In-memory dictionary-backed repository for managing Discipline objects in O(1) time.
    """

    def __init__(self):
        """
        Initializes a DisciplineRepository with an empty dictionary of disciplines.
        """
        self.__disciplines = {}

    def add(self, discipline):
        """
        Adds a discipline to the repository if its ID does not already exist.
        :param discipline: Discipline, the discipline object to add
        :raises RepositoryException: if a discipline with the same ID already exists
        :return: None
        """
        if discipline.get_id() in self.__disciplines:
            raise RepositoryException(f"Discipline with ID {discipline.get_id()} already exists!")
        self.__disciplines[discipline.get_id()] = discipline

    def find_by_id(self, discipline_id):
        """
        Searches for and returns the discipline with the given ID.
        :param discipline_id: int, ID of the discipline to find
        :raises RepositoryException: if no discipline with the given ID exists
        :return: Discipline, the matching discipline object
        """
        if discipline_id not in self.__disciplines:
            raise RepositoryException(f"Discipline with ID {discipline_id} not found!")
        return self.__disciplines[discipline_id]

    def get_all(self):
        """
        Returns a list of all stored disciplines.
        :return: list[Discipline], list of all registered disciplines
        """
        return list(self.__disciplines.values())

    def update(self, discipline):
        """
        Updates the name and teacher of the discipline matching the given object's ID.
        :param discipline: Discipline, object containing the updated data
        :raises RepositoryException: if no discipline with the given ID exists
        :return: None
        """
        if discipline.get_id() not in self.__disciplines:
            raise RepositoryException(f"Discipline with ID {discipline.get_id()} not found!")
        stored = self.__disciplines[discipline.get_id()]
        stored.set_name(discipline.get_name())
        stored.set_teacher(discipline.get_teacher())

    def delete(self, discipline_id):
        """
        Deletes the discipline with the specified ID from the repository.
        :param discipline_id: int, ID of the discipline to delete
        :raises RepositoryException: if no discipline with the given ID exists
        :return: None
        """
        if discipline_id not in self.__disciplines:
            raise RepositoryException(f"Discipline with ID {discipline_id} not found!")
        del self.__disciplines[discipline_id]

    def __len__(self):
        """
        Returns the total number of stored disciplines.
        :return: int, number of disciplines
        """
        return len(self.__disciplines)