

# with constructor

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."
    
# person1 = Person("Alice", 30)
# person2 = Person("Bob", 25)

# print(person1.name)
# print(person2.age)

# message = person1.greet()
# print(message)






# recursive function or non constructive

# class Person:
#     def greet(self, name, age):
#         return f"Hello, my name is {name} and my age is {age}"
# person1 = Person()
# person2 = Person()

# value1 = person1.greet("ram", 25)
# value2 = person2.greet("aaron", 18)

# print(value1)
# print(value2)



# single inheritance

# class Animal:
#     def speak(self):
#         return "Animal speaks"
# class  Dog(Animal):
#     def bark(self):
#         return "Dog barks"
    
# my_dog = Dog()
# print(my_dog.speak())
# print(my_dog.bark())


# multiple inheritance

# class A:
#     def method_A(self):
#         return "Method A"
# class B:
#     def method_B(self):
#         return "Method B"
# class C(A,B):
#     def method_C(self):
#         return "Method C" 
    
# obj_C = C()
# print(obj_C.method_A()) 
# print(obj_C.method_B()) 
# print(obj_C.method_C()) 


# multilevel inheritance

# class A:
#     def method_A(self):
#         return "Method A"
# class B(A):
#     def method_B(self):
#         return "Method B"
# class C(B):
#     def method_C(self):
#         return "Method C" 
    
# obj_C = C()
# print(obj_C.method_A()) 
# print(obj_C.method_B()) 
# print(obj_C.method_C())




# class rect:
#     def area(self, length, width):
#         return(length*width)

# class sq(rect):
#     def sq_area(self, length):
#         value = super().area(length,length)
#         return value
# box = sq()
# final_result = box.sq_area(5)





# duck typing



# import matplotlib.pyplot as plt

# x=[1,2,3,4,5]
# y = [2,3,5,7,11]
# x1 = [6,7,8,9,10]
# y1 = [2,3,5,7,11]

# plt.plot(x,y, marker= 'o', linestyle = '--', color = 'b', label = 'Prime Numbers')
# plt.plot(x1,y1, marker= 'o', linestyle = '--', color = 'r', label = 'Numbers')
# plt.xlabel('X Axis')
# plt.ylabel('Y Axis')
# plt.title('Prime numbers Plot')
# plt.legend()
# plt.show()









# method1 of try catch with many exception 

# try:
#     a = int(input("enter the number1: "))
#     b = int(input("enter the number2: "))
    
#     result = a/b 
#     print(result)
    
# except ZeroDivisionError as e:
#     print(e)
    
#     print("you have divided by zero")
#     a = int(input("ebter a number1: "))
#     b = int(input("ebter a number2: "))
    
    
#     result = a/b
#     print(result)
    
    
# except ValueError as e:
#     print(e)
    
#     print("you have entered the character")
#     a = int(input("ebter a number1: "))
#     b = int(input("ebter a number2: "))
    
    
    
    
    
    
# # method2 of try catch with one exception 

# try:
#     a = int(input("enter the number1: "))
#     b = int(input("enter the number2: "))
    
#     result = a/b 
#     print(result)
    
# except Exception as e:
#     print(e)
    
#     a = int(input("ebter a number1: "))
#     b = int(input("ebter a number2: "))
#     result = a/b 
    
    # print(result)
    
    
    
# method4 Custom Exception with multiple Exception handler
# class negative_error(Exception):
#     def __init__(self, message):
#         super().__init__(message)
# class zero_error(Exception):
#     def __init__(self, message):
#         super().__init__(message)

# try:
#     x= int(input("enter the positive number: "))
    
#     if x<0:
#         raise negative_error("sorry, no numbers below zero")
#     if x == 0:
#         raise zero_error ("sorry zero error")
# except negative_error as e:
#     print(e)
#     print("x value is negative")
#     x = int(input("enter the positive number"))
# except zero_error as e:
#     print(e)
#     print("x is xero")
#     x =1
    
    
    
    

import traceback
try:
    a = int(input("enter the number1: "))
    b = int(input("enter the number2: "))
    
    result = a/b 
    print(result)
    
except Exception as e:
    traceback.print_exc()
    print(e)
    
    a = int(input("ebter a number1: "))
    b = int(input("ebter a number2: "))
    result = a/b 
    print(result)
