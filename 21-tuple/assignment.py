# # Create a tuple containing the numbers 4, 7, and 9, then print the tuple.
# t = (4, 7, 9)
# print(t)

# # Given a tuple of four colors, print its first and last elements.
# t = ("red", "blue", "green", "yellow")
# print(t[0])
# print(t[-1])

# # Given a tuple of numbers, print the number of elements in it.
# t = (12, 5, 8, 20, 3)
# print(len(t))

# # Given a tuple of fruits and a fruit name, print True if the fruit is in the tuple; otherwise print False.
# t = ("apple", "mango", "pear")
# fruit = "mango"
# print(fruit in t)

# # Given a tuple of six numbers, print the elements from index 1 up to, but not including, index 4.
# t = (2, 4, 6, 8, 10, 12)
# print(t[1:4])

# # Given two tuples, join them in order and print the resulting tuple.
# t1 = (1, 3, 5)
# t2 = (2, 4)
# print(t1 + t2)

# # Given a tuple and a number, repeat the tuple that many times and print the result.
# t = ("ha", "ho")
# n = 3
# print(t * n)

# # Given a tuple of numbers and a target number, print how many times the target appears.
# t = (5, 2, 5, 7, 5, 9)
# target = 5
# print(t.count(target))

# # Given a tuple of numbers, print the smallest, largest, and sum of its values, each on a separate line.
# t = (14, 3, 9, 6)
# print(min(t))
# print(max(t))
# print(sum(t))

# # Given a tuple of a person's name, age, and city, unpack the values and print each on a separate line in that order.
# t = ("Mina", 21, "Pune")
# name, age, city = t
# print(name)
# print(age)
# print(city)

# # Given a tuple of numbers, print a new tuple with its elements in reverse order using slicing.
# t = (3, 6, 9, 12, 15)
# print(t[::-1])

# # Given a tuple of numbers, unpack the first value, the middle values, and the last value. Print them on separate lines.
# t = (10, 20, 30, 40, 50)
# first, *middle, last = t
# print(first)
# print(middle)
# print(last)

# # Given a tuple of numbers and a value to find, print the index of the value's first occurrence.
# t = (8, 4, 6, 4, 2)
# val = 4
# print(t.index(val))

# # Given a tuple of numbers, create and print a new tuple with the value 25 added to its end. Do not change the original tuple in place.
# t = (5, 10, 15, 20)
# new_t = t + (25,)
# print(new_t)

# # Given two numbers, swap their values using tuple unpacking. Print the swapped values on separate lines.
# a = 7
# b = 12
# a, b = b, a
# print(a)
# print(b)