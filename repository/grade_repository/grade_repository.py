from repository.repository_exception import RepositoryException


class GradeRepository:
    """
    In-memory dictionary-backed repository for managing GradeDTO objects in O(1) time.
    """

    def __init__(self):
        """
        Initializes a GradeRepository with an empty dictionary of grades.
        """
        self.__grades = {}

    def add(self, grade_dto):
        """
        Adds a grade to the repository if its ID does not already exist.
        :param grade_dto: GradeDTO, the grade object to add
        :raises RepositoryException: if a grade with the same ID already exists
        :return: None
        """
        if grade_dto.get_id() in self.__grades:
            raise RepositoryException(f"Grade with ID {grade_dto.get_id()} already exists!")
        self.__grades[grade_dto.get_id()] = grade_dto

    def find_by_id(self, grade_id):
        """
        Searches for and returns the grade with the given ID.
        :param grade_id: int, ID of the grade to find
        :raises RepositoryException: if no grade with the given ID exists
        :return: GradeDTO, the matching grade object
        """
        if grade_id not in self.__grades:
            raise RepositoryException(f"Grade with ID {grade_id} not found!")
        return self.__grades[grade_id]

    def get_all(self):
        """
        Returns a list of all stored grades.
        :return: list[GradeDTO], list of all registered grades
        """
        return list(self.__grades.values())

    def delete_by_student(self, student_id):
        """
        Deletes all grades associated with the given student ID (cascade delete).
        :param student_id: int, ID of the deleted student
        :return: int, number of deleted grades
        """
        to_remove = [
            gid for gid, grade in self.__grades.items()
            if grade.get_student_id() == student_id
        ]
        for gid in to_remove:
            del self.__grades[gid]
        return len(to_remove)

    def delete_by_discipline(self, discipline_id):
        """
        Deletes all grades associated with the given discipline ID (cascade delete).
        :param discipline_id: int, ID of the deleted discipline
        :return: int, number of deleted grades
        """
        to_remove = [
            gid for gid, grade in self.__grades.items()
            if grade.get_discipline_id() == discipline_id
        ]
        for gid in to_remove:
            del self.__grades[gid]
        return len(to_remove)

    def __len__(self):
        """
        Returns the total number of stored grades.
        :return: int, number of grades
        """
        return len(self.__grades)