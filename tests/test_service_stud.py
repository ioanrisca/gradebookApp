import unittest

from controller.service_exception import ServiceException
from controller.student_service.student_service import StudentService
from domain.gradedto import GradeDTO
from repository.grade_repository.grade_repository import GradeRepository
from repository.repository_exception import RepositoryException
from repository.student_repository.student_repository import StudentRepository


class TestServiceStud(unittest.TestCase):
    """
    Unit tests for StudentService operations, including random generation and cascade delete.
    """

    def setUp(self):
        """
        Initializes StudentRepository, GradeRepository, and StudentService.
        """
        self.student_repo = StudentRepository()
        self.grade_repo = GradeRepository()
        self.service = StudentService(self.student_repo, self.grade_repo)

    def test_crud_and_cascade_delete(self):
        """
        Tests adding, updating, finding, and cascade-deleting a student with associated grades.
        """
        self.service.add_student(1, "Denis")
        self.assertEqual(self.service.find_student(1).get_name(), "Denis")

        self.service.update_student(1, "Denis Updated")
        self.assertEqual(self.service.find_student(1).get_name(), "Denis Updated")

        self.grade_repo.add(GradeDTO(10, 1, 1, 9.0))
        self.assertEqual(len(self.grade_repo), 1)

        self.service.delete_student(1)
        self.assertRaises(RepositoryException, self.service.find_student, 1)
        self.assertEqual(len(self.grade_repo), 0)

    def test_generate_students(self):
        """
        Tests generating a valid number of random students and rejecting non-positive counts.
        """
        self.service.generate_students(5)
        for student_id in range(1, 6):
            self.assertEqual(self.service.find_student(student_id).get_id(), student_id)

        self.assertRaises(RepositoryException, self.service.find_student, 6)
        self.assertRaises(ServiceException, self.service.generate_students, 0)


if __name__ == '__main__':
    unittest.main()