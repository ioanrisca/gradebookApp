class Leader:
    """
    Data Transfer Object representing a student's name and computed average grade
    for statistical reports and rankings.
    """

    def __init__(self, name, average):
        """
        Initializes a Leader object.
        :param name: str, name of the student
        :param average: float, computed average grade of the student
        """
        self.__name = name
        self.__average = average

    def get_name(self):
        """
        Returns the student's name.
        :return: str, student's name
        """
        return self.__name

    def get_average(self):
        """
        Returns the student's average grade.
        :return: float, average grade
        """
        return self.__average

    def __eq__(self, other):
        """
        Checks equality between two Leader objects based on name and average.
        :param other: object, another object to compare with
        :return: bool, True if name and average match, False otherwise
        """
        if not isinstance(other, Leader):
            return False
        return self.__name == other.get_name() and self.__average == other.get_average()

    def __str__(self):
        """
        Returns a human-readable string representation of the Leader object.
        :return: str, formatted student name and average grade
        """
        return f"Student: {self.__name} - Average grade: {self.__average:.2f}"