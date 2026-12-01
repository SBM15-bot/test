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







#Simpl inheritance 2
from unicodedata import name


class Animal:
    def __init__(self, getName , getNumberOfLegs):
        self.name = getName
        self.numberOfLegs = getNumberOfLegs

class Dog(Animal):
    def __init__(self, getName, getNumberOfLegs, ):
        super().__init__(getName, getNumberOfLegs)

    def getName(self):
        return self.name
    def getNumberOfLegs(self):
        return self.numberOfLegs
        

c1 = Dog("Max", 4)
print("Dog Name:", c1.getName())
print("Number of Legs:", c1.getNumberOfLegs())



