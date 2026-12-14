import unittest

from domain.gradedto import GradeDTO
from domain.validators.grade_validator.grade_validator import GradeValidator
from domain.validators.validation_exception import ValidationException


class TestValidatorGrade(unittest.TestCase):
    """
    Unit tests for GradeValidator.
    """

    def setUp(self):
        """
        Initializes a stateless GradeValidator instance.
        """
        self.validator = GradeValidator()

    def test_grade_validator(self):
        """
        Tests boundary values [1, 10] and ensures out-of-range values or invalid IDs raise ValidationException.
        """
        self.validator.validate(GradeDTO(1, 1, 1, 6.5))
        self.validator.validate(GradeDTO(2, 1, 2, 10.0))
        self.validator.validate(GradeDTO(3, 2, 1, 1.0))

        self.assertRaises(ValidationException, self.validator.validate, GradeDTO(4, 2, 3, 0.9))
        self.assertRaises(ValidationException, self.validator.validate, GradeDTO(5, 3, 2, -1.0))
        self.assertRaises(ValidationException, self.validator.validate, GradeDTO(6, 3, 3, 10.1))
        self.assertRaises(ValidationException, self.validator.validate, GradeDTO(-1, 1, 1, 8.0))


if __name__ == '__main__':
    unittest.main()