# Practice Questions

#1. Create a list of five numbers and print the first and last elements.


# l=[1,2,3,4,5]
# print(l[0],l[-1])


#2. Create a list of five names. Update the second name.

# l=["Nirmal","Krish","Govind","Abhijit","Aman"]
# l[1]="keshav"
# print(l)

#3.Traverse a list of numbers using a for loop and print each number.

# l=[1,2,3,4,5]
# for i in l:
#     print(i)


#4. Add an element using append(), insert(), and extend(). Observe the difference.

# l=[1,2,3,4]
# l.append([5,6])
# l.insert(0,-1)
# l.extend([7,8,9])
# print(l)


#5.Remove an element using remove() and pop().


# l=[1,2,3,4,5]
# l.remove(3)
# print(l.pop(2))
# print(l)

#6. Check whether a given value exists in a list using in.


# l=[1,2,3,4,5]
# print(0 in l)


#7. Find the length of a list without manually counting its elements.

# l=[1,2,3,4,5]
# print(len(l))


#8. Given a list of ten numbers, print the first five elements using slicing.

# l=[1,2,3,4,5,6,7,8,9,10]

# print(l[0:5])



#9. Given a list, print every second element using slicing.

# l=[1,2,3,4,5]
# print(l[::2])


#10. Reverse a list using slicing without changing the original list.

# l=[1,2,3,4,5]
# new=l[::-1]
# print(l)
# print(new)



#11. Create a nested list containing three rows of three numbers. Print the middle element.

# l=[[1,2,3],[4,5,6],[7,8,9]]
# print(l[0])



#12. Traverse a 2D list using nested loops and print it in row-and-column format.

# l=[[1,2,3],
#    [4,5,6],
#    [7,8,9]]

# for i in l:
#     for j in i:
#         print(j,end="")
#     print()


#13. Create a 2 × 2 matrix and calculate the sum of all its elements.

# m=[[1,2],
#    [3,4]]
# sum=0
# for i in m:
#     for j in i:
#         sum+=j
# print(sum)

#14.Create two 2 × 2 matrices and add them using nested loops.



# m1=[[1,2],
#     [3,4]]
# m2=[[5,6],
#     [7,8]]
# result=[[0,0],
#         [0,0]]
# for i in range(len(m1)):
#     for j in range(len(m1[i])):
#         result[i][j]=m1[i][j]+m2[i][j]
# print(result)


