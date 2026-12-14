from domain.validators.validation_exception import ValidationException


class StudentValidator:
    """
    Stateless validator for Student domain objects.
    """

    def validate(self, student):
        """
        Validates a Student object's ID and name.
        :param student: Student, the student instance to validate
        :raises ValidationException: if the ID is negative or the name is empty/contains digits
        :return: None
        """
        errors = []
        if student.get_id() <= 0:
            errors.append("ID must be a positive integer!")

        name = student.get_name()
        if not name or not name.strip() or any(char.isdigit() for char in name):
            errors.append("Invalid name!")

        if errors:
            raise ValidationException(" ".join(errors))