matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

# for i in matrix:
#     for j in matrix:
#         avg = sum(j) / len(i)
# print(avg)

row = len(matrix)
col = len(matrix[0])
L = []

for j in range(col):
    if j%2 == 0:
        for i in range(row):
            L.append(matrix[i][j])
    else:
        for i in range(row -1, -1, -1):
            L.append(matrix[i][j])
print(L)