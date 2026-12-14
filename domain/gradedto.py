class GradeDTO:
    """
    Data Transfer Object (DTO) for persisting and transferring grade records
    using only student and discipline IDs.
    """

    def __init__(self, grade_id, student_id, discipline_id, value):
        """
        Initializes a GradeDTO object.
        :param grade_id: int, unique identifier of the grade
        :param student_id: int, ID of the student
        :param discipline_id: int, ID of the discipline
        :param value: float, numeric value of the grade
        """
        self.__id = grade_id
        self.__student_id = student_id
        self.__discipline_id = discipline_id
        self.__value = value

    def get_id(self):
        """
        Returns the grade's ID.
        :return: int, grade ID
        """
        return self.__id

    def get_student_id(self):
        """
        Returns the associated student's ID.
        :return: int, student ID
        """
        return self.__student_id

    def get_discipline_id(self):
        """
        Returns the associated discipline's ID.
        :return: int, discipline ID
        """
        return self.__discipline_id

    def get_value(self):
        """
        Returns the numeric value of the grade.
        :return: float, grade value
        """
        return self.__value

    def __eq__(self, other):
        """
        Checks equality between two GradeDTO objects based on their ID.
        :param other: object, another object to compare with
        :return: bool, True if other is a GradeDTO with the same ID, False otherwise
        """
        if not isinstance(other, GradeDTO):
            return False
        return self.__id == other.get_id()

    def __str__(self):
        """
        Returns a human-readable string representation of the GradeDTO.
        :return: str, formatted GradeDTO details
        """
        return (
            f"GradeDTO(id={self.__id}, student_id={self.__student_id}, "
            f"discipline_id={self.__discipline_id}, value={self.__value})"
        )