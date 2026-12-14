import unittest

from controller.grade_service.grade_service import GradeService
from controller.service_exception import ServiceException
from domain.discipline import Discipline
from domain.gradedto import GradeDTO
from domain.student import Student
from domain.validators.validation_exception import ValidationException
from repository.discipline_repository.discipline_repository import DisciplineRepository
from repository.grade_repository.grade_repository import GradeRepository
from repository.repository_exception import RepositoryException
from repository.student_repository.student_repository import StudentRepository


class TestGradeService(unittest.TestCase):
    """
    Unit tests for GradeService operations, sorting, and statistical reports.
    """

    def setUp(self):
        """
        Initializes repositories and GradeService with sample students, disciplines, and grades.
        """
        self.repo_stud = StudentRepository()
        self.repo_disc = DisciplineRepository()
        self.repo_grade = GradeRepository()
        self.service = GradeService(self.repo_stud, self.repo_disc, self.repo_grade)

        self.repo_stud.add(Student(1, "Denis"))
        self.repo_stud.add(Student(2, "Matei"))
        self.repo_stud.add(Student(3, "Onut"))

        self.repo_disc.add(Discipline(1, "Analiza", "Berinde"))
        self.repo_disc.add(Discipline(2, "Algebra", "Modoi"))
        self.repo_disc.add(Discipline(3, "Logica", "Pop"))
        self.repo_disc.add(Discipline(4, "FP", "Gabi"))

        self.repo_grade.add(GradeDTO(1, 1, 1, 6.5))
        self.repo_grade.add(GradeDTO(2, 1, 2, 7.0))
        self.repo_grade.add(GradeDTO(3, 2, 1, 8.0))
        self.repo_grade.add(GradeDTO(4, 2, 3, 5.9))
        self.repo_grade.add(GradeDTO(5, 3, 2, 9.0))
        self.repo_grade.add(GradeDTO(6, 3, 3, 3.2))

    def test_add_grade(self):
        """
        Tests adding valid grades and rejecting invalid values or non-existent references.
        """
        self.service.add_grade(7, 1, 4, 9.5)
        self.assertEqual(len(self.repo_grade), 7)
        self.assertRaises(ValidationException, self.service.add_grade, 8, 1, 4, 11.0)
        self.assertRaises(RepositoryException, self.service.add_grade, 9, 99, 1, 8.0)
        self.assertRaises(RepositoryException, self.service.add_grade, 10, 1, 99, 8.0)

    def test_find_grade(self):
        """
        Tests retrieving a resolved Grade object by ID.
        """
        grade = self.service.find_grade(2)
        self.assertEqual(grade.get_id(), 2)
        self.assertEqual(grade.get_student(), self.repo_stud.find_by_id(1))
        self.assertEqual(grade.get_discipline(), self.repo_disc.find_by_id(2))
        self.assertEqual(grade.get_value(), 7.0)
        self.assertRaises(RepositoryException, self.service.find_grade, 999)

    def test_get_all_grades(self):
        """
        Tests retrieving all grades as fully resolved Grade objects.
        """
        grades = self.service.get_all_grades()
        self.assertEqual(len(grades), 6)
        self.assertEqual(grades[0].get_student().get_name(), "Denis")
        self.assertEqual(grades[0].get_discipline().get_name(), "Analiza")

    def test_get_grades_for_discipline(self):
        """
        Tests filtering and sorting grades for a given discipline.
        """
        grades_disc_1 = self.service.get_grades_for_discipline(1)
        self.assertEqual(len(grades_disc_1), 2)
        self.assertEqual([g.get_student().get_name() for g in grades_disc_1], ["Denis", "Matei"])

        grades_disc_2 = self.service.get_grades_for_discipline(2)
        self.assertEqual(len(grades_disc_2), 2)
        for grade in grades_disc_2:
            self.assertEqual(grade.get_discipline().get_id(), 2)

        self.assertRaises(ServiceException, self.service.get_grades_for_discipline, 4)

    def test_get_top_20_percent_students(self):
        """
        Tests the top 20% students report for both insufficient and sufficient student counts.
        """
        self.assertRaises(ServiceException, self.service.get_top_20_percent_students)

        self.repo_stud.add(Student(4, "Ana"))
        self.repo_stud.add(Student(5, "Elena"))
        self.service.add_grade(7, 4, 1, 10.0)
        self.service.add_grade(8, 5, 1, 4.0)

        top_students = self.service.get_top_20_percent_students()
        self.assertEqual(len(top_students), 1)
        self.assertEqual(top_students[0].get_name(), "Ana")
        self.assertEqual(top_students[0].get_average(), 10.0)

    def test_get_students_average_over_5(self):
        """
        Tests retrieving students with an overall average grade >= 5.00.
        """
        students = self.service.get_students_average_over_5()
        self.assertEqual(len(students), 3)

    def test_sort_grades(self):
        """
        Tests sorting all grades by student name and then by discipline name.
        """
        sorted_grades = self.service.sort_grades()
        keys = [(g.get_student().get_name(), g.get_discipline().get_name()) for g in sorted_grades]
        self.assertEqual(keys, sorted(keys))


if __name__ == '__main__':
    unittest.main()