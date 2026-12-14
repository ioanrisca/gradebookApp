from domain.validators.validation_exception import ValidationException


class DisciplineValidator:
    """
    Stateless validator for Discipline domain objects.
    """

    def validate(self, discipline):
        """
        Validates a Discipline object's ID, name, and teacher name.
        :param discipline: Discipline, the discipline instance to validate
        :raises ValidationException: if any field is invalid
        :return: None
        """
        errors = []
        if discipline.get_id() <= 0:
            errors.append("ID must be a positive integer!")

        name = discipline.get_name()
        if not name or not name.strip() or any(char.isdigit() for char in name):
            errors.append("Invalid name!")

        teacher = discipline.get_teacher()
        if not teacher or not teacher.strip() or any(char.isdigit() for char in teacher):
            errors.append("Invalid teacher name!")

        if errors:
            raise ValidationException(" ".join(errors))