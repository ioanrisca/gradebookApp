import unittest

from domain.student import Student
from repository.repository_exception import RepositoryException
from repository.student_repository.student_repository import StudentRepository


class TestRepoStud(unittest.TestCase):
    """
    Unit tests for StudentRepository CRUD operations.
    """

    def setUp(self):
        """
        Initializes a StudentRepository populated with three sample students.
        """
        self.repo = StudentRepository()
        self.repo.add(Student(1, "Denis"))
        self.repo.add(Student(2, "Matei"))
        self.repo.add(Student(3, "Onut"))

    def test_add(self):
        """
        Tests adding new students and rejecting duplicate IDs.
        """
        self.assertEqual(len(self.repo), 3)
        self.assertRaises(RepositoryException, self.repo.add, Student(1, "Denis"))
        self.repo.add(Student(4, "Bianca"))
        self.assertEqual(len(self.repo), 4)

    def test_get_all(self):
        """
        Tests retrieving all stored students.
        """
        self.assertEqual(len(self.repo.get_all()), 3)
        self.repo.add(Student(4, "Bianca"))
        self.assertEqual(len(self.repo.get_all()), 4)

    def test_find_by_id(self):
        """
        Tests finding students by existing and non-existing IDs.
        """
        self.assertEqual(self.repo.find_by_id(1).get_name(), "Denis")
        self.assertEqual(self.repo.find_by_id(2).get_name(), "Matei")
        self.assertRaises(RepositoryException, self.repo.find_by_id, 5)

    def test_update(self):
        """
        Tests updating existing students and handling non-existing IDs.
        """
        self.repo.update(Student(1, "Anto"))
        self.assertEqual(len(self.repo), 3)
        self.assertEqual(self.repo.find_by_id(1).get_name(), "Anto")

        self.repo.update(Student(3, "Marian"))
        self.assertEqual(len(self.repo), 3)
        self.assertEqual(self.repo.find_by_id(3).get_name(), "Marian")

        self.assertRaises(RepositoryException, self.repo.update, Student(4, "Matei"))

    def test_delete(self):
        """
        Tests deleting students by ID and handling already deleted/missing IDs.
        """
        self.repo.delete(1)
        self.assertEqual(len(self.repo), 2)
        self.repo.delete(2)
        self.assertEqual(len(self.repo), 1)
        self.assertRaises(RepositoryException, self.repo.delete, 1)


if __name__ == '__main__':
    unittest.main()