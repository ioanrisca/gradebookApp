import unittest

from domain.discipline import Discipline
from domain.validators.discipline_validator.discipline_validator import DisciplineValidator
from domain.validators.validation_exception import ValidationException


class TestValidatorDisc(unittest.TestCase):
    """
    Unit tests for DisciplineValidator.
    """

    def setUp(self):
        """
        Initializes a stateless DisciplineValidator instance.
        """
        self.validator = DisciplineValidator()

    def test_discipline_validator(self):
        """
        Tests valid disciplines and ensures invalid IDs, names, or teacher names raise ValidationException.
        """
        self.validator.validate(Discipline(1, "Analiza", "Berinde"))

        self.assertRaises(ValidationException, self.validator.validate, Discipline(2, "Algebra1", "Modoi"))
        self.assertRaises(ValidationException, self.validator.validate, Discipline(3, "Logica", "Pop1"))
        self.assertRaises(ValidationException, self.validator.validate, Discipline(4, "FP1", "Gabi1"))
        self.assertRaises(ValidationException, self.validator.validate, Discipline(5, "   ", "Modoi"))
        self.assertRaises(ValidationException, self.validator.validate, Discipline(0, "Analiza", "Berinde"))


if __name__ == '__main__':
    unittest.main()