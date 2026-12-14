class ServiceException(Exception):
    """
    Custom exception raised for business logic errors in the Service (Controller) layer.
    """

    def __init__(self, message):
        """
        Initializes a ServiceException instance.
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