# # 1. Given a list of numbers, print its first and last items using indexing.
# n = int(input())
# nums = list(map(int, input().split()))
# print(f"First: {nums[0]}")
# print(f"Last: {nums[-1]}")

# # 2. Given a list of colors and a position, print the color at that position. Positions start at 0.
# n = int(input())
# colors = input().split()
# pos = int(input())
# print(colors[pos])

# # 3. Given a list of foods, print the second item from the end using a negative index.
# n = int(input())
# foods = input().split()
# print(foods[-2])

# # 4. Given a list of scores, a position, and a new score, replace the item at that position and print the list.
# n = int(input())
# scores = list(map(int, input().split()))
# pos = int(input())
# new_score = int(input())
# scores[pos] = new_score
# print(scores)

# # 5. Given a list of numbers, use slicing to print its first three items.
# n = int(input())
# nums = list(map(int, input().split()))
# print(nums[:3])

# # 6. Given a list of letters, use slicing to print items from index 2 through the end.
# n = int(input())
# letters = input().split()
# print(letters[2:])

# # 7. Given a list of numbers, use slicing with a step to print every second item, starting with the first.
# n = int(input())
# nums = list(map(int, input().split()))
# print(nums[::2])

# # 8. Given a list of letters, use slicing to print the items in reverse order.
# n = int(input())
# letters = input().split()
# print(letters[::-1])

# # 9. Given a list of numbers and one more number, add the new number to the end with append() and print the list.
# n = int(input())
# nums = list(map(int, input().split()))
# extra = int(input())
# nums.append(extra)
# print(nums)

# # 10. Given two lists of numbers, add all items from the second list to the first using extend().
# n1 = int(input())
# list1 = list(map(int, input().split()))
# n2 = int(input())
# list2 = list(map(int, input().split()))
# list1.extend(list2)
# print(list1)

# # 11. Given a list of numbers and a target number, use count() to print how many times the target appears.
# n = int(input())
# nums = list(map(int, input().split()))
# target = int(input())
# print(nums.count(target))

# # 12. Given a list of numbers, use the sort() method to arrange them from smallest to largest.
# n = int(input())
# nums = list(map(int, input().split()))
# nums.sort()
# print(nums)

# # 13. A nested list holds two rows of numbers. Print the number in the second row and first column.
# rows, cols = map(int, input().split())
# matrix = [list(map(int, input().split())) for _ in range(rows)]
# print(matrix[1][0])

# # 14. Given a 2 x 3 matrix, print the sum of each row on a separate line.
# rows, cols = map(int, input().split())
# matrix = [list(map(int, input().split())) for _ in range(rows)]
# for row in matrix:
#     print(sum(row))

# # 15. Given two 2 x 2 matrices, add numbers at matching row and column positions. Print the result matrix.
# rows, cols = map(int, input().split())
# m1 = [list(map(int, input().split())) for _ in range(rows)]
# m2 = [list(map(int, input().split())) for _ in range(rows)]
# for i in range(rows):
#     res_row = [m1[i][j] + m2[i][j] for j in range(cols)]
#     print(*res_row)