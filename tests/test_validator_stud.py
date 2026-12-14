import unittest

from domain.student import Student
from domain.validators.student_validator.student_validator import StudentValidator
from domain.validators.validation_exception import ValidationException


class TestValidatorStud(unittest.TestCase):
    """
    Unit tests for StudentValidator.
    """

    def setUp(self):
        """
        Initializes a stateless StudentValidator instance.
        """
        self.validator = StudentValidator()

    def test_student_validator(self):
        """
        Tests valid students and ensures invalid IDs or names raise ValidationException.
        """
        self.validator.validate(Student(1, "Denis"))
        self.validator.validate(Student(2, "Matei"))

        self.assertRaises(ValidationException, self.validator.validate, Student(3, "Onut35"))
        self.assertRaises(ValidationException, self.validator.validate, Student(4, "   "))
        self.assertRaises(ValidationException, self.validator.validate, Student(0, "Denis"))


if __name__ == '__main__':
    unittest.main()