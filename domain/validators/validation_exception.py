class ValidationException(Exception):
    """
    Custom exception raised when domain entity validation fails.
    """

    def __init__(self, message):
        """
        Initializes a ValidationException instance.
        :param message: str, descriptive validation error message
        """
        super().__init__(message)
        self.__message = message

    def get_message(self):
        """
        Returns the validation error message.
        :return: str, error message
        """
        return self.__message