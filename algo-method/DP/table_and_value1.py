A = [[0] * 4 for _ in range(4)]

A[0][0], A[0][1], A[0][2], A[0][3] = map(int,input().split())

for i in range(1, 4):
    for j in range(4):
        if j - 1 >= 0:
            A[i][j] += A[i - 1][j - 1]
        A[i][j] += A[i - 1][j]
        if j + 1 <= 3:
            A[i][j] += A[i - 1][j + 1]

print(A[3][3])

