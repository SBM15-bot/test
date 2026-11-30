# A = 10 
# B = 20

# if A>B:
#     print("A is greater")
# elif B>A:
#     print("B is greater")
# else:
#     print("Both are equal")



# class Person:
#     dept = "comp"


#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# def getage(self):
#     return self.age
        

# p1 = Person("shubham",69)
# p_name = p1.name
# print("Name =",p_name)
# print("age =",p1.age)





# import math

# class circle:
#     pi = 3.14

    
#     def __init_(self,radius):
#         self.radius = radius

#         def area(self):
#             return math.pi * self.radius

#         radius = float(input("enter radius"))
#         circle = circle(radius)
#         area = circle.calculate_area()

#         print("area =", area)


        
        


# class course_info:

#     def __init__(self,collegename,coursename,duration):
#         self.collegename = collegename
#         self.coursename = coursename 
#         self.duration = duration

#         c1 = course_info("saraswati","CSE(aiml)",4)
#         c1_name=c1.coursename
#         c1_cname=c1.collegename
#         c1_duration=c1.duration

#         print("my course is",c1_cname,"of duration",c1_duration,"years at",c1_cname)

        
     


class Bank:
    def __init__(self,ac_no,bal):
        self.ac_no = ac_no
        self.bal = bal
    
    def deposite(self, amount):
        self.bal = bal+amount
        print("Balance =",self.bal)
        
ac_no =1000
bal = 2000
amount = 3000

b1 = Bank(ac_no, bal)
b1.deposite(amount)