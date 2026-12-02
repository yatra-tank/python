matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

m, n = len(matrix), len(matrix[0])
L, R = 0, n - 1
T, B = 0, m - 1
res = []

while T <= B and L <= R:
    for col in range(L, R + 1):
        res.append(matrix[T][col])
    T += 1

    for row in range(T, B + 1):
        res.append(matrix[row][R])
    R -= 1

    if not (T <= B and L <= R):
        break

    for col in range(R, L - 1, -1):
        res.append(matrix[B][col])
    B -= 1

    for row in range(B, T - 1, -1):
        res.append(matrix[row][L])
    L += 1

print(res)