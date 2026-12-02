# 1.Create a tuple containing five numbers and print it.

# tup=(1,2,3,4,5)
# print(tup)

# 2.Create a tuple containing your name, age, and city. Print each value using indexing.

# info=("Govind",18,"Kanpur")
# print(info[0])
# print(info[1])
# print(info[2])


# 3.Create a tuple of six fruits. Print the first, third, and last elements.

# fruits=("apple","mango","pear","grapes","strawberry")
# print(fruits[0])
# print(fruits[2])
# print(fruits[-1])

# 4.Create a tuple of numbers from 1 to 10. Print the elements from index 2 to index 6 using slicing.

# nums=(1,2,3,4,5,6,7,8,9,10)

# print(nums[2:6])

# 5.Reverse a tuple using slicing.

# nums=(1,2,3,4,5,6,7,8,9,10)
# print(nums[::-1])

# 6.Join two tuples using the + operator.

# a=(1,2)
# b=(4,5)
# print(a+b)


# 7.Repeat a tuple three times using the * operator.

# a=(1,2)
# print(a*3)

# 8.Check whether the number 50 exists in a given tuple.

# a=(1,2,3,4,50)
# print(50 in a)

# 9.Count how many times the number 10 appears in a tuple.

# a=(10,2,45,3,10)
# print(a.count(10))

# 10.Find the smallest, largest, and total of all numbers in a tuple.


# a=(1,2,3,4,7,0)

# print(max(a))
# print(min(a))
# print(sum(a))

# 11.Use a for loop to print every element of a tuple.


# a=(1,2,3,4,5)
# for i in a:
#     print(a)

# 12.Create a tuple with one element and check its data type.


# a=("Govind",)
# print(type(a))


# 13.Try to change an element in a tuple. Observe the error and explain why it occurs.


# a=(1,2,3)
# a[1]=0
# print(a)
# type error occures because tuples are immutable


# 14.Unpack a tuple containing a person's name, age, and marks into three variables.
# info=("Govind",18,280)

# name,age,marks=info
# print(name)
# print(age)
# print(marks)

# 15.Swap two variables using tuple unpacking.


# a=10
# b=5
# a,b=b,a
# print(a)
# print(b)