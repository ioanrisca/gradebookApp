class RepositoryException(Exception):
    """
    Custom exception raised for errors occurring in the persistence (Repository) layer.
    """

    def __init__(self, message):
        """
        Initializes a RepositoryException instance.
        :param message: str, descriptive error message
        """
        super().__init__(message)
        self.__message = message

    def get_message(self):
        """
        Returns the exception message.
        :return: str, error message
        """
        return self.__message