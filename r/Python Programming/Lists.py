# fruits = ['apple', 'banana', 'cherry']
# print(fruits[0])
# fruits[1] = 'orange'
# print(fruits)
# print(len(fruits))
# #2
# numbers = [i for i in range(1,11)]
# print(numbers[0:3])
# print(numbers[-3:len(numbers)])
#3
# number = [5,3,9,1,7]
# number.sort()
# print(number)
# number.append(10)
# print(number)
# number.remove(3)
# print(number)

# #4
# names = ['Alice', 'bob', 'Charlie']
# names.insert(1,'David')
# print(names)

# # #5
# tu = tuple((10,20))
# print(tu)
# # tu[0] = 50

# #6
# lst = list(tu)
# lst[0] = 50
# tu = tuple(lst)
# print(tu)

#7.
# my_set = {1,2,3,3,4}
# print(my_set)
# my_set.add(5)
# my_set.discard(2)
# print(my_set)

#8.
# a = {1,2,3}
# b = {3,4,5}
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))

#9.
# student = {'name' : 'john', 'age' : 20, 'grade' : 'A'}
# print(student['name'])
# print(student.get('name'))
# student.update({'grade' : 'A-'})
# print(student)
# student['grade'] = "A+"
# print(student)
# student['State'] = "Hyderabad"
# print(student)

# 10
friends = {'Rehan':12345, 'Nouman' : 678910, 'Uzair' :  1112131415}
# print(friends.keys())
# print(friends.values())
# print(friends.items())

#Challenge Problems
# n = int(input("Enter the Number of Elements: "))
# lst = []
# for i in range(0,n):
#     x = int(input())
#     lst.append(x)
# print(set(lst))

products = {'phone' : 9980000,
            'laptop' : 120000,
            'car' : 8000000}
sort_list = []
for key, value in products.items():
    print(value)
    sort_list.append(value)
print(sort_list)
sort_list.sort()
print("The highest costed item price is ",sort_list[-1])

for keys,values in friends.items():
    products.update({keys:values})
print(products)