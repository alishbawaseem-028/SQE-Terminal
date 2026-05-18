import unittest
from main import StudentGradeSystem


class TestStudentGradeSystem(unittest.TestCase):

    def setUp(self):
        self.system = StudentGradeSystem()

    # Test Add Student
    def test_add_student(self):

        result = self.system.add_student("Ali", 85)

        self.assertEqual(result, "Student added successfully")

    # Test Duplicate Student
    def test_duplicate_student(self):

        self.system.add_student("Ali", 85)

        result = self.system.add_student("Ali", 90)

        self.assertEqual(result, "Student already exists")

    # Test Invalid Marks
    def test_invalid_marks(self):

        result = self.system.add_student("Ahmed", 120)

        self.assertEqual(result, "Invalid marks")

    # Test Update Marks
    def test_update_marks(self):

        self.system.add_student("Ali", 80)

        result = self.system.update_marks("Ali", 95)

        self.assertEqual(result, "Marks updated successfully")

    # Test Delete Student
    def test_delete_student(self):

        self.system.add_student("Ali", 80)

        result = self.system.delete_student("Ali")

        self.assertEqual(result, "Student deleted successfully")

    # Test Grade Calculation
    def test_calculate_grade(self):

        grade = self.system.calculate_grade(92)

        self.assertEqual(grade, "A")

    # Test Result
    def test_get_result(self):

        self.system.add_student("Ali", 88)

        result = self.system.get_result("Ali")

        self.assertEqual(result["Grade"], "B")


if __name__ == "__main__":
    unittest.main()