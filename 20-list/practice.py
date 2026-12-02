# # Create a list of five numbers and print the first and last elmentts.
# L = [1, 2, 3, 4, 5]
# print(f"first element: {L[0]}, last element: {L[-1]}")

# # Create a list of five names. Update the second name.
# L = ["Aditi", "Hely", "Madhura", "Yashvi","Eva"]
# L[1] = "Pappu"
# print(L)

# # Traverse a list of numbers usinf a for loop and print each number.
# L = [1, 2, 3, 4, 5]
# for i in L:
#     print(i)

# # Add an element using append(), insert(), and extend(),. Observe the difference.
# L = [1, 2, 3, 4, 5]
# L.append(6)
# L.insert(3, 9)
# L.extend([7, 8])
# print(L)

# # Remove am element using remove() and pop().
# L = [1, 2, 3, 4, 5]
# L.remove(3)
# L.pop()
# print(L)

# # Check whether a given value exists in a list using in.
# L = [1, 2, 3, 4, 5]
# value = 9
# if value in L:
#     print(True)
# else:
#     print(False)

# # Find the length of a list wiouthout manually countinf its elements.
# L = [1, 2, 3, 4, 5]
# print(len(L))

# # Given a list of ten numbers, print the first five elements using slicing.
# L = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(L[:5])

# # Given a list, print every second element using slicing.
# L = [1, 2, 3, 4, 5]
# print(L[::2])

# # Reverse a list using slicing without modifying the original.
# L = [1, 2, 3, 4, 5]
# rev = L[::-1]
# print(rev)

# # Create a nested list containing three rows of three numbers. Print the middle element.
# grid = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# print("Middle element:", grid[1][1])

# # Traverse a 2D list using nested loops and print it in row-and-column format.
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6]
# ]

# for r in range(len(matrix)):
#     for c in range(len(matrix[r])):
#         print(f"({r}, {c}) = {matrix[r][c]}", end="  ")
#     print()

# # Create a 2 × 2 matrix and calculate the sum of all its elements.
# matrix = [
#     [2, 4],
#     [6, 8]
# ]

# total = 0
# for row in matrix:
#     for val in row:
#         total += val

# print("Sum:", total)

# # Create two 2 × 2 matrices and add them using nested loops.
# a = [
#     [1, 2],
#     [3, 4]
# ]
# b = [
#     [5, 6],
#     [7, 8]
# ]

# result = [[0, 0], [0, 0]]
# for i in range(2):
#     for j in range(2):
#         result[i][j] = a[i][j] + b[i][j]

# print("Sum matrix:", result)