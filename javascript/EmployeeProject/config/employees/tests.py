# tests.py

from django.test import TestCase
from .models import Employee


class EmployeeModelTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name="shubham",
            email="shubham@gmail.com",
            department="AIML",
            salary=59000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "")

    def test_employee_email(self):
        self.assertEqual(self.employee.email, "shubham@gmail.com")

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "AIML")

    def test_employee_salary(self):
        self.assertEqual(self.employee.salary, 59000)

    def test_string_representation(self):
        self.assertEqual(str(self.employee), "shubham")
