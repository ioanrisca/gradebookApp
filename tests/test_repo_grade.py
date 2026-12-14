import unittest

from domain.gradedto import GradeDTO
from repository.grade_repository.grade_repository import GradeRepository
from repository.repository_exception import RepositoryException


class TestGradeRepo(unittest.TestCase):
    """
    Unit tests for GradeRepository operations including cascade delete helpers.
    """

    def setUp(self):
        """
        Initializes a GradeRepository populated with six sample GradeDTOs.
        """
        self.repo = GradeRepository()
        self.repo.add(GradeDTO(11, 1, 1, 6.5))
        self.repo.add(GradeDTO(12, 1, 2, 7.0))
        self.repo.add(GradeDTO(21, 2, 1, 8.0))
        self.repo.add(GradeDTO(22, 2, 3, 5.9))
        self.repo.add(GradeDTO(31, 3, 2, 9.0))
        self.repo.add(GradeDTO(32, 3, 3, 3.2))

    def test_add(self):
        """
        Tests adding new grades and rejecting duplicate grade IDs.
        """
        self.assertEqual(len(self.repo), 6)
        self.repo.add(GradeDTO(1, 1, 1, 6.5))
        self.assertEqual(len(self.repo), 7)
        self.repo.add(GradeDTO(2, 1, 5, 10.0))
        self.assertEqual(len(self.repo), 8)
        self.assertRaises(RepositoryException, self.repo.add, GradeDTO(1, 2, 10, 8.0))

    def test_get_all(self):
        """
        Tests retrieving all stored grades.
        """
        self.assertEqual(len(self.repo.get_all()), 6)
        self.repo.add(GradeDTO(1, 1, 1, 6.5))
        self.assertEqual(len(self.repo.get_all()), 7)

    def test_find_by_id(self):
        """
        Tests finding grades by existing and non-existing IDs.
        """
        grade = self.repo.find_by_id(11)
        self.assertEqual(grade.get_student_id(), 1)
        self.assertEqual(grade.get_discipline_id(), 1)
        self.assertEqual(grade.get_value(), 6.5)

        grade = self.repo.find_by_id(22)
        self.assertEqual(grade.get_student_id(), 2)
        self.assertEqual(grade.get_discipline_id(), 3)
        self.assertEqual(grade.get_value(), 5.9)

        self.assertRaises(RepositoryException, self.repo.find_by_id, 100)

    def test_delete_by_student(self):
        """
        Tests deleting all grades associated with a specific student ID.
        """
        self.repo.delete_by_student(1)
        self.assertEqual(len(self.repo), 4)
        self.assertRaises(RepositoryException, self.repo.find_by_id, 11)
        self.assertRaises(RepositoryException, self.repo.find_by_id, 12)

    def test_delete_by_discipline(self):
        """
        Tests deleting all grades associated with a specific discipline ID.
        """
        self.repo.delete_by_discipline(3)
        self.assertEqual(len(self.repo), 4)
        self.assertRaises(RepositoryException, self.repo.find_by_id, 22)
        self.assertRaises(RepositoryException, self.repo.find_by_id, 32)


if __name__ == '__main__':
    unittest.main()