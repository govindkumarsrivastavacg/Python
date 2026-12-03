# Problem 1 — Easy
# Problem Statement: Create a tuple containing the numbers 4, 7, and 9, then print the tuple. Input: No input. Output:

# (4, 7, 9)


# tup=(4,7,9)
# print(tup)



# Problem 2 — Easy
# Problem Statement: Given a tuple of four colors, print its first and last elements. Input: ("red", "blue", "green", "yellow") Output:

# red
# yellow

# color= ("red", "blue", "green", "yellow")
# print(color[-1])



# Problem 3 — Easy
# Problem Statement: Given a tuple of numbers, print the number of elements in it. Input: (12, 5, 8, 20, 3) Output:

# 5



# l=(5,7,3,8,31,9)
# print(len(l))



# Problem 4 — Easy
# Problem Statement: Given a tuple of fruits and a fruit name, print True if the fruit is in the tuple; otherwise print False. Input:

# ("apple", "mango", "pear")
# mango
# Output:

# True

# fruits=("apple", "mango", "pear")
# print("mango" in fruits)


# Problem 5 — Easy
# Problem Statement: Given a tuple of six numbers, print the elements from index 1 up to, but not including, index 4. Input: (2, 4, 6, 8, 10, 12) Output:

# (4, 6, 8)




# l=(1,2,3,4,5,6,7,8)
# print(l[1:4])


# Problem 6 — Intermediate
# Problem Statement: Given two tuples, join them in order and print the resulting tuple. Input:

# (1, 3, 5)
# (2, 4)
# Output:

# (1, 3, 5, 2, 4)


# tup1=(1, 3, 5)
# tup2=(2, 4)
# print(tup1+tup2)


# Problem 7 — Intermediate
# Problem Statement: Given a tuple and a number, repeat the tuple that many times and print the result. Input:

# ("ha", "ho")
# 3
# Output:

# ('ha', 'ho', 'ha', 'ho', 'ha', 'ho')

# t=("ha", "ho")
# print(t*3)



# Problem 8 — Intermediate
# Problem Statement: Given a tuple of numbers and a target number, print how many times the target appears. Input:

# (5, 2, 5, 7, 5, 9)
# 5
# Output:

# 3

# target=5
# tup=(5, 2, 5, 7, 5, 9)
# print(tup.count(target))

# Problem 9 — Intermediate
# Problem Statement: Given a tuple of numbers, print the smallest, largest, and sum of its values, each on a separate line. Input: (14, 3, 9, 6) Output:

# 3
# 14
# 32

# tup=(4,6,9,3,2,7,9,1,10)
# print(min(tup))
# print(max(tup))
# print(sum(tup))


# Problem 10 — Intermediate
# Problem Statement: Given a tuple of a person's name, age, and city, unpack the values and print each on a separate line in that order. Input: ("Mina", 21, "Pune") Output:

# Mina
# 21
# Pune

# info=("Mina",21,"Pune")
# name,age,city=info
# print(name)
# print(age)
# print(city)


# Problem 11 — Challenging
# Problem Statement: Given a tuple of numbers, print a new tuple with its elements in reverse order using slicing. Input: (3, 6, 9, 12, 15) Output:

# (15, 12, 9, 6, 3)

# tup=(1,2,3,4,5)
# print(tup[::-1])



# Problem 12 — Challenging
# Problem Statement: Given a tuple of numbers, unpack the first value, the middle values, and the last value. Print them on separate lines. The middle values must be printed as a list. Input: (10, 20, 30, 40, 50) Output:

# 10
# [20, 30, 40]
# 50


# first,*middle,last=(10,20,30,40,50)
# print(first)
# print(middle)
# print(last)


# Problem 13 — Challenging
# Problem Statement: Given a tuple of numbers and a value to find, print the index of the value's first occurrence. Input:

# (8, 4, 6, 4, 2)
# 4
# Output:

# 1

# tup=(8,4,6,4,2)
# print(tup.index(4))


# Problem 14 — Challenging
# Problem Statement: Given a tuple of numbers, create and print a new tuple with the value 25 added to its end. Do not change the original tuple in place. Input: (5, 10, 15, 20) Output:

# (5, 10, 15, 20, 25)



# tup=(5,10,15,20)
# t2=(25,)
# new=tup+t2
# print(new)

# Problem 15 — Challenging
# Problem Statement: Given two numbers, swap their values using tuple unpacking. Print the swapped values on separate lines. Input:

# 7
# 12
# Output:

# 12
# 7

# a=7
# b=12
# a,b=b,a
# print(a)
# print(b)