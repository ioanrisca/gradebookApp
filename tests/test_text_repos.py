import os
import tempfile
import unittest

from domain.discipline import Discipline
from domain.gradedto import GradeDTO
from domain.student import Student
from repository.discipline_repository.discipline_text_repository import DisciplineTextRepository
from repository.grade_repository.grade_text_repository import GradeTextRepository
from repository.repository_exception import RepositoryException
from repository.student_repository.student_text_repository import StudentTextRepository


class TestTextRepositories(unittest.TestCase):
    """
    Unit tests for file-backed text repositories (Student, Discipline, and Grade).
    Uses a temporary directory that is automatically cleaned up after each test.
    """

    def setUp(self):
        """
        Creates a temporary directory for test data files.
        """
        self.temp_dir = tempfile.TemporaryDirectory()

    def tearDown(self):
        """
        Cleans up the temporary directory and all files created inside it.
        """
        self.temp_dir.cleanup()

    def test_student_text_repository(self):
        """
        Tests persisting, reloading, updating, and deleting students in StudentTextRepository.
        """
        file_path = os.path.join(self.temp_dir.name, "students.txt")

        repo = StudentTextRepository(file_path)
        self.assertEqual(len(repo), 0)

        repo.add(Student(1, "Denis"))
        repo.add(Student(2, "Matei"))
        repo.update(Student(1, "Denis Updated"))

        reloaded = StudentTextRepository(file_path)
        self.assertEqual(len(reloaded), 2)
        self.assertEqual(reloaded.find_by_id(1).get_name(), "Denis Updated")
        self.assertEqual(reloaded.find_by_id(2).get_name(), "Matei")

        reloaded.delete(2)
        reloaded_after_delete = StudentTextRepository(file_path)
        self.assertEqual(len(reloaded_after_delete), 1)
        self.assertRaises(RepositoryException, reloaded_after_delete.find_by_id, 2)

    def test_discipline_text_repository(self):
        """
        Tests persisting, reloading, updating, and deleting disciplines in DisciplineTextRepository.
        """
        file_path = os.path.join(self.temp_dir.name, "disciplines.txt")

        repo = DisciplineTextRepository(file_path)
        repo.add(Discipline(1, "Analiza", "Berinde"))
        repo.add(Discipline(2, "Algebra", "Modoi"))
        repo.update(Discipline(2, "ASC", "Sotropa"))

        reloaded = DisciplineTextRepository(file_path)
        self.assertEqual(len(reloaded), 2)
        self.assertEqual(reloaded.find_by_id(2).get_name(), "ASC")
        self.assertEqual(reloaded.find_by_id(2).get_teacher(), "Sotropa")

        reloaded.delete(1)
        reloaded_after_delete = DisciplineTextRepository(file_path)
        self.assertEqual(len(reloaded_after_delete), 1)
        self.assertRaises(RepositoryException, reloaded_after_delete.find_by_id, 1)

    def test_grade_text_repository_and_cascade_persistence(self):
        """
        Tests persisting grades and cascade-delete operations in GradeTextRepository.
        """
        file_path = os.path.join(self.temp_dir.name, "grades.txt")

        repo = GradeTextRepository(file_path)
        repo.add(GradeDTO(1, 1, 1, 9.5))
        repo.add(GradeDTO(2, 1, 2, 8.0))
        repo.add(GradeDTO(3, 2, 2, 7.5))

        reloaded = GradeTextRepository(file_path)
        self.assertEqual(len(reloaded), 3)
        self.assertEqual(reloaded.find_by_id(1).get_value(), 9.5)

        reloaded.delete_by_student(1)
        reloaded_after_stud = GradeTextRepository(file_path)
        self.assertEqual(len(reloaded_after_stud), 1)
        self.assertEqual(reloaded_after_stud.find_by_id(3).get_student_id(), 2)

        reloaded_after_stud.delete_by_discipline(2)
        reloaded_after_disc = GradeTextRepository(file_path)
        self.assertEqual(len(reloaded_after_disc), 0)

    def test_empty_lines_ignored(self):
        """
        Tests that blank lines in text files are safely ignored during loading.
        """
        file_path = os.path.join(self.temp_dir.name, "students_blank.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("\n1,Denis\n\n   \n2,Matei\n\n")

        repo = StudentTextRepository(file_path)
        self.assertEqual(len(repo), 2)
        self.assertEqual(repo.find_by_id(1).get_name(), "Denis")
        self.assertEqual(repo.find_by_id(2).get_name(), "Matei")


if __name__ == '__main__':
    unittest.main()