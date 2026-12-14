from domain.validators.validation_exception import ValidationException


class GradeValidator:
    """
    Stateless validator for Grade and GradeDTO objects.
    """

    def validate(self, grade):
        """
        Validates a grade's ID and numeric value (must be in [1, 10]).
        :param grade: Grade or GradeDTO, the grade instance to validate
        :raises ValidationException: if the ID is non-positive or value is outside [1, 10]
        :return: None
        """
        errors = []
        if grade.get_id() <= 0:
            errors.append("Grade ID must be a positive integer!")

        if not 1 <= grade.get_value() <= 10:
            errors.append("Invalid grade value!")

        if errors:
            raise ValidationException(" ".join(errors))