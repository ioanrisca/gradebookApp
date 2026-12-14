class Discipline:
    """
    Domain entity representing a university/school discipline.
    """

    def __init__(self, discipline_id, name, teacher):
        """
        Initializes a Discipline object.
        :param discipline_id: int, unique identifier of the discipline
        :param name: str, name of the discipline
        :param teacher: str, name of the teacher
        """
        self.__id = discipline_id
        self.__name = name
        self.__teacher = teacher

    def get_id(self):
        """
        Returns the discipline's ID.
        :return: int, discipline ID
        """
        return self.__id

    def get_name(self):
        """
        Returns the discipline's name.
        :return: str, discipline name
        """
        return self.__name

    def set_name(self, value):
        """
        Updates the discipline's name.
        :param value: str, new discipline name
        :return: None
        """
        self.__name = value

    def get_teacher(self):
        """
        Returns the teacher's name.
        :return: str, teacher's name
        """
        return self.__teacher

    def set_teacher(self, value):
        """
        Updates the teacher's name.
        :param value: str, new teacher's name
        :return: None
        """
        self.__teacher = value

    def __eq__(self, other):
        """
        Checks equality between two Discipline objects based on their ID.
        :param other: object, another object to compare with
        :return: bool, True if other is a Discipline with the same ID, False otherwise
        """
        if not isinstance(other, Discipline):
            return False
        return self.__id == other.get_id()

    def __str__(self):
        """
        Returns a human-readable string representation of the discipline.
        :return: str, formatted discipline details
        """
        return f"ID: {self.__id}; Name: {self.__name}; Teacher: {self.__teacher}"