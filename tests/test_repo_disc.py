import unittest

from domain.discipline import Discipline
from repository.discipline_repository.discipline_repository import DisciplineRepository
from repository.repository_exception import RepositoryException


class TestRepoDisc(unittest.TestCase):
    """
    Unit tests for DisciplineRepository CRUD operations.
    """

    def setUp(self):
        """
        Initializes a DisciplineRepository populated with three sample disciplines.
        """
        self.repo = DisciplineRepository()
        self.repo.add(Discipline(1, "Analiza", "Berinde"))
        self.repo.add(Discipline(2, "Algebra", "Modoi"))
        self.repo.add(Discipline(3, "Logica", "Pop"))

    def test_add(self):
        """
        Tests adding new disciplines and rejecting duplicate IDs.
        """
        self.assertEqual(len(self.repo), 3)
        self.assertRaises(RepositoryException, self.repo.add, Discipline(1, "Analiza", "Berinde"))
        self.repo.add(Discipline(4, "FP", "Mircea"))
        self.assertEqual(len(self.repo), 4)

    def test_get_all(self):
        """
        Tests retrieving all stored disciplines.
        """
        self.assertEqual(len(self.repo.get_all()), 3)
        self.repo.add(Discipline(4, "FP", "Mircea"))
        self.assertEqual(len(self.repo.get_all()), 4)

    def test_find_by_id(self):
        """
        Tests finding disciplines by existing and non-existing IDs.
        """
        disc = self.repo.find_by_id(1)
        self.assertEqual(disc.get_name(), "Analiza")
        self.assertEqual(disc.get_teacher(), "Berinde")

        disc = self.repo.find_by_id(3)
        self.assertEqual(disc.get_name(), "Logica")
        self.assertEqual(disc.get_teacher(), "Pop")

        self.assertRaises(RepositoryException, self.repo.find_by_id, 5)

    def test_update(self):
        """
        Tests updating existing disciplines and handling non-existing IDs.
        """
        self.repo.update(Discipline(1, "Analiza", "NuBerinde"))
        self.assertEqual(len(self.repo), 3)
        self.assertEqual(self.repo.find_by_id(1).get_name(), "Analiza")
        self.assertEqual(self.repo.find_by_id(1).get_teacher(), "NuBerinde")

        self.repo.update(Discipline(2, "ASC", "Sotropa"))
        self.assertEqual(len(self.repo), 3)
        self.assertEqual(self.repo.find_by_id(2).get_name(), "ASC")
        self.assertEqual(self.repo.find_by_id(2).get_teacher(), "Sotropa")

        self.assertRaises(RepositoryException, self.repo.update, Discipline(5, "ASC", "Sotropa"))

    def test_delete(self):
        """
        Tests deleting disciplines by ID and handling already deleted/missing IDs.
        """
        self.repo.delete(1)
        self.assertEqual(len(self.repo), 2)
        self.repo.delete(2)
        self.assertEqual(len(self.repo), 1)
        self.assertRaises(RepositoryException, self.repo.delete, 1)


if __name__ == '__main__':
    unittest.main()