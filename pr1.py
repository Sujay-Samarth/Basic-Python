# # sting,int,float ,boolen


# name="sujay"

# print(f"my name is {name}")

# age=21

# # type casting

# age=str(age)

# print(type(age))

# name=input("enter your name: ")

# l=int(input("Emter Length"))
# b=int(input("Emter breath"))
# area=l*b
# print(f"The area of rectangle is {area}")

# arthimatic operators --> +, _ , *, /, % 
# import math
# # radius=int(input("Enter radius of circle: "))
# # area= math.pi* pow(radius,2)
# # print(f"The area of circle is {area}")

# a=4
# b=5
# c=math.sqrt(pow(a,2)+pow(b,2))
# print(f"area-->{c}")

# if satements
# number = int(input("Enter a number: "))
# if number < 0:
#     print("number is negative")
# elif number==0:
#     print("number qual 0")
    
# else:
#     print("number is positive")
# -----------------------------------------
# year= int(input("Enter a year: "))
# if (year%4==0 and year%100 !=0) or (year%400==0):
# #     print(f"{year} is a leap year")
# # else:
# #     print(f"{year} is not a leap year")
# #     # ------------------------------------------

# one=int(input("Enter first number: "))
# two=int(input("Enter second number: "))
# three=int(input("Enter third number: "))
# if (one == two == three):
#     print("All numbers are equal")

# elif one > two and one > three:
#     print(f"{one} is the largest number")
# elif two > one and two > three:
#    print(f"{two} is the largest number") 
# else:
#     print(f"{three} is the largest number")
    # ----------------------------------------

# num = int(input("Enter a number: "))
# if num%2==0:
#     print("num is even")
# else:
#     print("num is odd")
# --------------------------------

# letter= input("Enter a letter: ").lower()


# num=int(input("Enter a number: "))
# print("num is even" if num%2==0 else "num is odd")

# ---------------------------------
# password = ""
# while password != "python":
#     password = input("Enter password: ")
# #     print("Access granted!")
# ------------------------------------
# # num = int(input("Enter a number: "))
# # while num != 0:
# #     num = int(input("Enter a number: "))

# # print("end loop")
# --------------------------------------

# Write a Python program that keeps asking the user to enter numbers.
# Add each number to a total sum.
# The loop should stop when the user enters 0.
# After the loop ends, print the total sum of all numbers entered (excluding the final 0).

# Enter a number: 5
# Enter a number: 3
# Enter a number: -2
# Enter a number: 0
# Total sum is: 6

# num = int(input("Enter a number: "))
# total = 0
# while num != 0:
#     num = int(input("Enter a number: "))
#     total += num
# print("loop ended")
# print("Total sum is:", total)
# --------------------------------------

# Write a Python program that keeps asking the user to enter numbers.
# Count how many positive numbers the user enters.
# The loop should stop when the user enters 0.
# After the loop ends, print the count of positive numbers entered.

# count=0
# num = int(input("Enter a number: "))
# while num !=0:
#     num = int(input("Enter a number: "))
#     if num>0:
#         count += 1
# print("Loop ended")
# print(f"You entered {count} positive numbers.")
# --------------------------------------

# for i in range(1, 11):
#     if i % 2 == 0:
#         print(f"{i} is even")
#     else:
#         print(f"{i} is odd")
# # ----------------------------------------

# for i in range(1, 3):
#     for j in range(1, 4):
#          print(i,j)
    
# # ---------------------------------------------
# . Print numbers from 1 to 10 using a for loop.
# for row in range(1, 4):      # 3 rows
#     for col in range(1, 6):  # 5 columns
#         print(row, end=" ")
#     print()  # Move to next line after each row
# ---------------------------------------------
# 2. Print all even numbers between 1 and 20 using a for loop.

# for i in range(1,21):
#     if i%2==0:
#         print(f"{i} is even")
#     else:
#         print(f"{i} is odd")
#     ----------------------------------------
# 3. Print the multiplication table of a number entered by the user (up to 10).

# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(f"{num} x {i} = {num * i}")

# 5 x 1 = 5
# 5 x 2 = 10
# ...
# 5 x 10 = 50
#-----------------------------------------
# 4. Print the first 10 square numbers (1, 4, 9, ..., 100) using a for loop.
# for i in range(1, 11):
#     print(f"The square of {i} is {i**2}")#    print(f"The square of {i} is {pow(i, 2)}")

# The square of 1 is 1
# The square of 2 is 4
# The square of 3 is 9
# The square of 4 is 16
#-----------------------------------------
# 4. Print each character of a string entered by the user, one per line.


# something=input("Enter something: ")
# for char in something:
#     print(char)
# ---------------------------------------
# 5. Print a right-angled triangle pattern using asterisks (*).
# rows = int(input("Enter number of rows: "))
# for row in range(1, rows + 1):  # Loop through each row
#     for col in range(1, row + 1):  # Loop through each column in the current row
#         print("*", end=" ")  # Print an asterisk without a newline
#     print()  # Move to the next line after each row
# ----------------------------------------
# 5. Print the sum of all numbers from 1 to 100 using a for loop.

# count = 0
# for i in range(1, 101):
#     count += i
# print("sum of 1-100 is:", count)
# ------------------------------------------------
# asdas=((1,2,3),(4,5,6),(7,8,9),("#",0,"*"))
# for i in asdas:
#     for j in i: 
#         print(j, end=" ")
#     print()  # Move to the next line after each row
# -------------Dictionaries---------------------------
# consession stand program

# menu = {"Popcorn": 5,
#          "Soda": 3,
#            "Candy": 2, 
#            "Nachos": 4}
# order = []
# total = 0
# while True:
#     print("Menu:")
#     for item, price in menu.items():
#         print(f"{item}: ${price}")
#     choice = input("Enter the item you want to order (or 'done' to finish): ").capitalize()
#     if choice == 'Done':
#         break
#     elif choice in menu:
#         order.append(choice)
#         total += menu[choice]
#         print(f"{choice} added to your order. Current total: ${total}")
#     else:
#         print("Item not on the menu. Please choose again.")
# print("Your order:", ", ".join(order))
# print(f"Total amount due: ${total}")
# --------------------------------------------------
# menu = {"Popcorn": 5,
#          "Soda": 3,
#            "Candy": 2, 
#            "Nachos": 4}
# order = []
# total = 0
# while True:
#     food= input("Enter the item you want to order (or 'done' to finish): ").capitalize()
#     if food == "Done":
#         break
#     elif menu.get(food) is not None:
#         order.append(food)
#         total += menu[food]
# for food in order:
#     total += menu.get(food)
#     print(f"{food} ",end =" ")
# print()
# print(f"Total amount due: ${total:.2f}")

# -----------Random numbers---------------------

# number guseeing game
# import random
# low = 1
# high = 100
# answer = random.randint(low, high)
# print(f"Guess a number between {low} and {high}.")
# while True:
#     guess = int(input("Enter your guess: "))
#     if guess < low or guess > high:
#         print(f"Please enter a number between {low} and {high}.")
#     elif guess < answer:
#         print("Too low! Try again.")
#     elif guess > answer:
#         print("Too high! Try again.")
#     else:
#         print("Congratulations! You've guessed the number!")
#         break
# This code implements a number guessing game where the user has to guess a randomly generated number between 1 and 100.
# -------------------------------------------------
# functions

# def add(a, b):
#     return a + b
# print(add(4,3))

# def add(*args):
#     total = 0
#     for num in args:
#         total += num
#     return total
# print(add(1, 2, 3, 4, 5))  # Output: 15

# def address(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
# address(name="Sujay", city="Pune", country="India")

# This function takes a variable number of keyword arguments and prints each key-value pair.
# a=[i**2 for i in range(1, 11)]
# print(a)

# num=[-1,2,-3,4]
# pos_num=[i for i in num if i>0]
# print(pos_num)  # Output: [2, 4]


#----------Insted of using IF-ELSE manytimes----------
# def weekofday(day):
#     match day:
#         case 1:
#             return "Monday"
#         case 2:
#             return "Tuesday"
#         case 3:
#             return "Wednesday"
#         case 4:
#             return "Thursday"
#         case 5:
#             return "Friday"
#         case 6:
#             return "Saturday"
#         case 7:
#             return "Sunday"
#         case _:
#             return "Invalid day"
# something = int(input("Enter a number (1-7) for the day of the week: "))
# print(weekofday(something)) 

# def fun1():
#     a=1
#     print("hi",a)
# fun1()
# ARBITATY *ARGS-----(TUPLE)--------
# def name(*args):
#     total=0
#     for x in args:
#         total+=x
#     print(total) #return(total)
# name(1,2,3) #print(name(1,2,3))

# def name(*args):
#     for i in args:
#         print(i, end=" ")
# name("mr", "sdsada")

# **KWARGS(FOR DICTONARY)-------------
# class student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# student1 = student("Sujay", 21)
# student2 = student("John", 22)

# print(f"Student 1: {student1.name}, Age: {student1.age}")

# class MathUtils:
#     @staticmethod
#     def add(a, b):
#         return a + b
# print(MathUtils.add(1,3))


# class TemperatureConverter:
#     @staticmethod
#     def celsius_to_fahrenheit(c):
#         return (c * 9/5) + 32

#     @staticmethod
#     def fahrenheit_to_celsius(f):
#         return (f - 32) * 5/9

# print(TemperatureConverter.celsius_to_fahrenheit(0))    # 32.0
# print(TemperatureConverter.fahrenheit_to_celsius(100))  # 37.77

# class Person:
#     def __init__(self, age):
#         self._age = age

#     @property
#     def age(self):
#         print("Getting age...")
#         return self._age

#     @age.setter
#     def age(self, value):
#         print("Setting age...")
#         if value < 0:
#             raise ValueError("Age can't be negative")
#         self._age = value

#     @age.deleter
#     def age(self):
#         print("Deleting age...")
#         del self._age
# p = Person(25)

# print(p.age)      # 👈 Calls the @property (getter)
# p.age = 30        # 👈 Calls the @setter
# # p.age = -5        # ❌ Raises error: Age can't be negative
# del p.age          # 👈 

# | Feature     | What it does                     | Example        |
# | ----------- | -------------------------------- | -------------- |
# | `@property` | Gets value like a variable       | `print(p.age)` |
# | `@setter`   | Sets value with validation/rules | `p.age = 25`   |
# | `@deleter`  | Deletes the value                | `del p.age`    |

# file_path= "poly.py"
# with open(file_path, 'r') as file:
#     content = file.read()
# print("Content of the file:")
# print(content)
# This code reads the content of a file named 'poly.py' and prints it to the console.

# txt_data = "iam sujay"
# file_path = "Output.txt"
# with open(file_path, 'w') as file:
#     file.write(txt_data)
#     print(f"Data written to {file_path}")
# This code writes the string "iam sujay" to a file named 'Output.txt'.
# code for file detection
# import os
# file_path = "Output.txt"
# if os.path.exists(file_path):
#     print(f"{file_path} exists.")
#     if os.path.isfile(file_path):
#         print(f"{file_path} is a file.")
#     elif os.path.isdir(file_path):
#         print(f"{file_path} is a directory.")
# else:
#     print(f"{file_path} does not exist.")