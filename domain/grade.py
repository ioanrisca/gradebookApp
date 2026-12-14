class Grade:
    """
    Domain entity representing a full grade record linking a Student and a Discipline
    with a numeric grade value.
    """

    def __init__(self, grade_id, student, discipline, value):
        """
        Initializes a Grade object.
        :param grade_id: int, unique identifier of the grade
        :param student: Student, the student who received the grade
        :param discipline: Discipline, the discipline for which the grade was awarded
        :param value: float, numeric value of the grade
        """
        self.__id = grade_id
        self.__student = student
        self.__discipline = discipline
        self.__value = value

    def get_id(self):
        """
        Returns the grade's ID.
        :return: int, grade ID
        """
        return self.__id

    def get_student(self):
        """
        Returns the associated Student object.
        :return: Student, associated student
        """
        return self.__student

    def get_discipline(self):
        """
        Returns the associated Discipline object.
        :return: Discipline, associated discipline
        """
        return self.__discipline

    def get_value(self):
        """
        Returns the numeric value of the grade.
        :return: float, grade value
        """
        return self.__value

    def __eq__(self, other):
        """
        Checks equality between two Grade objects based on their ID.
        :param other: object, another object to compare with
        :return: bool, True if other is a Grade with the same ID, False otherwise
        """
        if not isinstance(other, Grade):
            return False
        return self.__id == other.get_id()

    def __str__(self):
        """
        Returns a human-readable string representation of the grade.
        :return: str, formatted grade summary
        """
        return (
            f"Student {self.__student.get_name()} got a {self.__value} "
            f"in {self.__discipline.get_name()}."
        )