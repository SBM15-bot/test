# class Calculator:
#     def __init__(self, first_no, second_no):
#         self.first_no = first_no
#         self.second_no = second_no

#     def addition(self):
#         return self.first_no + self.second_no

#     def subtraction(self):
#         return self.first_no - self.second_no

#     def multiplication(self):
#         return self.first_no * self.second_no

#     def division(self):
#         if self.second_no == 0:
#             return "Cannot divide by zero"
#         return self.first_no / self.second_no


# c = Calculator(10, 5)
# print("Addition is:", c.addition())
# print("Subtraction is:", c.subtraction())
# print("Multiplication is:", c.multiplication())
# print("Division is:", c.division()) 









# class shape:
#     def calc_area():
#         pass
#     def calc_peri():
#         pass
#     class circle(shape):

#         def __init__(self,r):
#             self.r = r


#         def calc_area(self):
#             return math.pi * r * 

#         def calc_peri(self):
#             return 2 * math.pi * r   







# #Simpl inheritance 2
# from unicodedata import name


# class Animal:
#     def __init__(self, getName , getNumberOfLegs):
#         self.name = getName
#         self.numberOfLegs = getNumberOfLegs

# class Dog(Animal):
#     def __init__(self, getName, getNumberOfLegs, ):
#         super().__init__(getName, getNumberOfLegs)

#     def getName(self):
#         return self.name
#     def getNumberOfLegs(self):
#         return self.numberOfLegs
        

# c1 = Dog("Max", 4)
# print("Dog Name:", c1.getName())
# print("Number of Legs:", c1.getNumberOfLegs())






# class company:
#     def get_company_name(self):
#         print("in parent class company")
#         return 'google'

# class employee(company):
#     def info(self):

#         c_name = super().get_company_name()
#         print("sonal works at", c_name)


# #Multilevel inheritance 1
# class Vehical:
#     def vahical_info(self):
#         print("In parent class Vehical")

# class Car(Vehical):
#     def car_info(self):
#         print("In child class Car")

# class SportsCar(Car):
#     def sports_car_info(self):
#         print("In grand child class SportsCar")

# s1 = SportsCar()
# s1.sports_car_info()
# s1.car_info()
# s1.vahical_info()#Multilevel inheritance 1
# class Vehical:
#     def vahical_info(self):
#         print("In parent class Vehical")

# class Car(Vehical):
#     def car_info(self):
#         print("In child class Car")

# class SportsCar(Car):
#     def sports_car_info(self):
#         print("In grand child class SportsCar")

# s1 = SportsCar()
# s1.sports_car_info()
# s1.car_info()
# s1.vahical_info()




# class person:
#     def person_info(self,name,age):
#         self.name = name
#         self.age = age
#         print("name = ",self.name)
#         print("age = ",self.age)

# class company:
#     def company_info(self,company_name,location):
#         print('inside company class')
#         print("company name = ",company_name,"location = ",location)

# class employee(person,company):
#     def employee_info(self,salary,skills):
#         print('inside employee class')
#         print("salary = ",salary)
#         print("skills = ",skills)

# emp = employee()
# emp.person_info("om",10)
# emp.company_info("microsoft","ghansoli")
# emp.employee_info(50000,["python","java"])





# class Student:
#     def __init__(self, name, roll_no, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks

#     def display(self):
#         print("name:", self.name)
#         print("roll number:", self.roll_no)
#         print("marks:", self.marks)

# class StudentManagementSystem:
#     def __init__(self):
#         self.students = []

#     def add_student(self, name, roll_no, marks):
#         # Use a different variable name ('new_student') so it doesn't clash with the class name
#         new_student = Student(name, roll_no, marks)
#         self.students.append(new_student)
#         return True

#     def display_students(self):
#         for s in self.students:
#             # Access object attributes with dot notation (s.name) instead of dictionary brackets
#             print(f"Name: {s.name}, Roll No: {s.roll_no}, Marks: {s.marks}")

# def main():
#     system = StudentManagementSystem()
#     system.add_student("shubham", 10, "69")
#     system.display_students()

# # Must have double underscores around 'main'
# if __name__ == "__main__":
#     main()






class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()
                return
        print("Student with roll number", roll_no, "not found.")


def main():
    
    sms = StudentManagementSystem()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student by Roll Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = float(input("Enter marks: "))
            sms.add_student(name, roll_no, marks)
            print("Student added successfully!")

        elif choice == "2":
            print("\n--- Student Records ---")
            sms.display_students()

        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            sms.find_student(roll_no)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()



