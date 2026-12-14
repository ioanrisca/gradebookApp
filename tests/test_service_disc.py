import unittest

from controller.discipline_service.discipline_service import DisciplineService
from domain.gradedto import GradeDTO
from domain.validators.validation_exception import ValidationException
from repository.discipline_repository.discipline_repository import DisciplineRepository
from repository.grade_repository.grade_repository import GradeRepository
from repository.repository_exception import RepositoryException


class TestServiceDisc(unittest.TestCase):
    """
    Unit tests for DisciplineService CRUD operations, validation, and cascade delete.
    """

    def setUp(self):
        """
        Initializes DisciplineRepository, GradeRepository, and DisciplineService.
        """
        self.disc_repo = DisciplineRepository()
        self.grade_repo = GradeRepository()
        self.service = DisciplineService(self.disc_repo, self.grade_repo)

    def test_add_and_find_discipline(self):
        """
        Tests adding valid disciplines, finding them by ID, and rejecting invalid or duplicate entries.
        """
        self.service.add_discipline(1, "Analiza", "Berinde")
        disc = self.service.find_discipline(1)
        self.assertEqual(disc.get_name(), "Analiza")
        self.assertEqual(disc.get_teacher(), "Berinde")

        self.assertRaises(RepositoryException, self.service.add_discipline, 1, "Algebra", "Modoi")
        self.assertRaises(ValidationException, self.service.add_discipline, 2, "FP1", "Mircea")
        self.assertRaises(ValidationException, self.service.add_discipline, 3, "FP", "Mircea1")
        self.assertRaises(RepositoryException, self.service.find_discipline, 99)

    def test_update_discipline(self):
        """
        Tests updating an existing discipline and rejecting invalid data or missing IDs.
        """
        self.service.add_discipline(1, "Analiza", "Berinde")
        self.service.update_discipline(1, "Algebra", "Modoi")
        updated = self.service.find_discipline(1)
        self.assertEqual(updated.get_name(), "Algebra")
        self.assertEqual(updated.get_teacher(), "Modoi")

        self.assertRaises(ValidationException, self.service.update_discipline, 1, "   ", "Modoi")
        self.assertRaises(RepositoryException, self.service.update_discipline, 99, "Logica", "Pop")

    def test_get_all_disciplines(self):
        """
        Tests retrieving all registered disciplines.
        """
        self.assertEqual(len(self.service.get_all_disciplines()), 0)
        self.service.add_discipline(1, "Analiza", "Berinde")
        self.service.add_discipline(2, "Algebra", "Modoi")
        self.assertEqual(len(self.service.get_all_disciplines()), 2)

    def test_delete_discipline_cascade(self):
        """
        Tests deleting a discipline and verifying that associated grades are also removed.
        """
        self.service.add_discipline(1, "Analiza", "Berinde")
        self.service.add_discipline(2, "Algebra", "Modoi")
        self.grade_repo.add(GradeDTO(10, 1, 1, 9.0))
        self.grade_repo.add(GradeDTO(11, 2, 1, 8.0))
        self.grade_repo.add(GradeDTO(12, 1, 2, 7.5))

        self.service.delete_discipline(1)
        self.assertRaises(RepositoryException, self.service.find_discipline, 1)
        self.assertEqual(len(self.grade_repo), 1)
        self.assertEqual(self.grade_repo.find_by_id(12).get_discipline_id(), 2)
        self.assertRaises(RepositoryException, self.service.delete_discipline, 1)


if __name__ == '__main__':
    unittest.main()