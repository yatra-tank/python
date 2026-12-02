# # Create a tuple containing five numbers and print it.
# t = (1, 2, 3, 4, 5)
# for i in t:
#     print(i)

# # Create a tuple containing your name, age, and city. Print each value using indexing.
# t = ("Yatra", 18, "Jamnagar")
# print(t[0], t[1], t[2])

# # Create a tuple of six fruits. Print the first, third, and last elements.
# t = ("apple", "banana", "kiwi", "fig", "mango", "peach")
# print(t[0], t[2], t[-1])

# # Create a tuple of numbers from 1 to 10. Print the elements from index 2 to index 6 using slicing.
# t = (1, 2, 3, 4, 5, 6, 7, 8 ,9, 10)
# print(t[2: 6])

# # Reverse a tuple using slicing.
# t = (1, 2, 3, 4, 5)
# print(t[::-1])

# # Join two tuples using the + operator.
# t1 = (5, 4, 3, 2, 1)
# t2 = (10, 9, 8, 7, 6)
# print(t2 + t1)

# # Repeat a tuple three times using the * operator.
# t = (5, 6, 7, 8, 9)
# print(t * 3)

# # Check whether the number 50 exists in a given tuple.
# t = (10, 20, 30, 40, 50)
# if 50 in t:
#     print(True)
# else:
#     print(False)

# # Count how many times the number 10 appears in a tuple.
# t = (10, 20, 30, 40, 50, 10, 60)
# print(t.count(10))

# # Find the smallest, largest, and total of all numbers in a tuple.
# t = (20, 50, 30, 10, 70, 60)
# print(f"smallest: {min(t)}, largest: {max(t)}, total: {sum(t)}")

# # Use a for loop to print every element of a tuple.
# t = (1, 2, 3, 4, 5)
# for i in t:
#     print(i)

# # Create a tuple with one element and check its data type.
# t = (30)
# print(type(t))

# # Try to change an element in a tuple. Observe the error and explain why it occurs.
# t = (45, 34, 23, 12, 56)
# print(t[3] = 68)

# # Unpack a tuple containing a person's name, age, and marks into three variables.
# t = ("Yatra", 18, 90)
# name, age, marks = t[0], t[1], t[2]
# print(name, age, marks)

# # Swap two variables using tuple unpacking.
# t = (90, 70)
# a, b = t[1], t[0]
# print(a, b)