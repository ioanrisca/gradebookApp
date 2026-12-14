class Student:
    """
    Domain entity representing a student.
    """

    def __init__(self, student_id, name):
        """
        Initializes a Student object.
        :param student_id: int, unique identifier of the student
        :param name: str, full name of the student
        """
        self.__id = student_id
        self.__name = name

    def get_id(self):
        """
        Returns the student's ID.
        :return: int, student ID
        """
        return self.__id

    def get_name(self):
        """
        Returns the student's name.
        :return: str, student name
        """
        return self.__name

    def set_name(self, value):
        """
        Updates the student's name.
        :param value: str, new student name
        :return: None
        """
        self.__name = value

    def __eq__(self, other):
        """
        Checks equality between two Student objects based on their ID.
        :param other: object, another object to compare with
        :return: bool, True if other is a Student with the same ID, False otherwise
        """
        if not isinstance(other, Student):
            return False
        return self.__id == other.get_id()

    def __str__(self):
        """
        Returns a human-readable string representation of the student.
        :return: str, formatted student details
        """
        return f"ID: {self.__id}; Name: {self.__name}"