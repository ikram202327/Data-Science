# def average(a, b, c):
#     d = (a + b + c)/3.0
#     print(d)
#     return d
# o1 = average(10, 20, 30)
# print(o1)
# def student(name, age):
#     print(f"Name: {name}, Age: {age}")
#     return name, age

# print(student(age=20, name="Bob"))

# def name(first_name, last_name):
#     print(f"First Name: {first_name}, Last Name: {last_name}")
#     return first_name, last_name
# x = name('helo', 'world')

# difference = lambda x,y : x-y
# print(difference(10, 5))

# fibonacci = lambda x : 0 if x == 0 else 1 if x == 1 else fibonacci(x - 1) + fibonacci(x - 2)
# print(fibonacci(10))
# import math 
# print(math.sqrt(16))
# import numpy as np
# arr = np.array([1,2,3])
# print(arr)

# average = lambda x, y : int((x + y)/2.0)
# x = average(2,4)
# print("X = ", x, sep = "")

# sum = lambda x, y : x + y  

# z =  sum(2, 3) # z is a global variable
# print(z)

# # Keyword for referring global varible
# def average(a, b):
#     ''' a, b are local variables; Can't use them outside the function'''
#     c = (a + b )/2
#     global z
#     z = 32
#     return c
# c = average(8,10)
# print(c)
# print(z)

# print(average.__doc__)
# sum.__doc__ =     ''' x, y are local variables; Can't use them outside the function'''
# # As sum() is a lambda function
# print(sum.__doc__)

#Modules 
# import factorial as d
# print(d.factorial(5))

# Practice Set 

# #1
# def greet():
#     print("Hello, Python Learner!")
# greet()

# #2
# square = lambda num : num*num
# print(square(24))

# #3
# def full_name(first, last):
#     print(f"{first} {last}")
# full_name(last = "nouman",first = "ali")

# #4 
# calculate_area = lambda length, width = 5: length * width
# a = calculate_area(6,8)
# print(a)
# b = calculate_area(6)
# print(b)

# #5.
# add = lambda x, y : x + y
# print(add(89,98))

# #6. IMP
# l = [1,2,3,4,5]
# square = lambda x : x*x
# print(list(map(square, l)))

# # 7.
# def factorial(n):
#     if n == 1:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(6))

# 8.IMP
# x = int(input("Enter number: "))
# def digits(n):
#     sum = 0
#     while n > 0:
#             k =  n % 10
#             sum += k
#             n//=10
#     print(sum)   
# digits(x)
# #Function Based Answer
# def digit(n):
#     if n==0:
#         return 0
#     return n%10 + digit(n//10)
# print("Digits sum of 387 =",digit(387))

# 9.
# import math
# print(math.sqrt(144))
# x = math.radians(90)
# print(math.sin(x))

#10.
# import requests
# x = requests.get("https://api.github.com")
# print(x.json())

# 11
# def increment():
#     counter = 0
#     counter += 1
