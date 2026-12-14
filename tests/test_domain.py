import unittest

from domain.discipline import Discipline
from domain.grade import Grade
from domain.gradedto import GradeDTO
from domain.leader import Leader
from domain.student import Student


class TestDomain(unittest.TestCase):
    """
    Unit tests for domain entities and DTOs (getters, setters, equality, string formatting).
    """

    def test_student(self):
        """
        Tests Student getters, setter, equality, and string representation.
        """
        s1 = Student(1, "Denis")
        s2 = Student(1, "Other Name")
        s3 = Student(2, "Matei")

        self.assertEqual(s1.get_id(), 1)
        self.assertEqual(s1.get_name(), "Denis")
        s1.set_name("Denis Pop")
        self.assertEqual(s1.get_name(), "Denis Pop")
        self.assertEqual(s1, s2)
        self.assertNotEqual(s1, s3)
        self.assertNotEqual(s1, "not a student")
        self.assertEqual(str(s1), "ID: 1; Name: Denis Pop")

    def test_discipline(self):
        """
        Tests Discipline getters, setters, equality, and string representation.
        """
        d1 = Discipline(1, "Analiza", "Berinde")
        d2 = Discipline(1, "Other", "Other")
        d3 = Discipline(2, "Algebra", "Modoi")

        d1.set_name("Analiza Matematica")
        d1.set_teacher("Prof. Berinde")
        self.assertEqual(d1.get_name(), "Analiza Matematica")
        self.assertEqual(d1.get_teacher(), "Prof. Berinde")
        self.assertEqual(d1, d2)
        self.assertNotEqual(d1, d3)
        self.assertEqual(str(d1), "ID: 1; Name: Analiza Matematica; Teacher: Prof. Berinde")

    def test_grade_and_grade_dto(self):
        """
        Tests Grade and GradeDTO getters, equality, and string representations.
        """
        student = Student(1, "Denis")
        discipline = Discipline(2, "Algebra", "Modoi")
        grade = Grade(10, student, discipline, 9.5)
        grade_same_id = Grade(10, student, discipline, 5.0)

        self.assertEqual(grade.get_id(), 10)
        self.assertEqual(grade.get_student(), student)
        self.assertEqual(grade.get_discipline(), discipline)
        self.assertEqual(grade.get_value(), 9.5)
        self.assertEqual(grade, grade_same_id)
        self.assertEqual(str(grade), "Student Denis got a 9.5 in Algebra.")

        dto = GradeDTO(10, 1, 2, 9.5)
        self.assertEqual(dto.get_id(), 10)
        self.assertEqual(dto.get_student_id(), 1)
        self.assertEqual(dto.get_discipline_id(), 2)
        self.assertEqual(dto.get_value(), 9.5)
        self.assertEqual(dto, GradeDTO(10, 3, 4, 5.0))

    def test_leader(self):
        """
        Tests Leader getters, equality, and string representation.
        """
        l1 = Leader("Denis", 8.75)
        l2 = Leader("Denis", 8.75)
        l3 = Leader("Matei", 9.0)

        self.assertEqual(l1.get_name(), "Denis")
        self.assertEqual(l1.get_average(), 8.75)
        self.assertEqual(l1, l2)
        self.assertNotEqual(l1, l3)
        self.assertEqual(str(l1), "Student: Denis - Average grade: 8.75")


if __name__ == '__main__':
    unittest.main()