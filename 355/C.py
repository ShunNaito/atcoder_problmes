N, T = map(int,input().split())
A = list(map(int,input().split()))

row = [0] * N
column = [0] * N
diagonal_line1 = 0
diagonal_line2 = 0

for i in range(T):
    Ai = A[i] - 1
    cell_i = Ai // N
    cell_j = Ai % N
    row[cell_i] += 1
    column[cell_j] += 1
    if cell_i == cell_j:
        diagonal_line1 += 1
    if cell_i + cell_j == N - 1:
        diagonal_line2 += 1
    if row[cell_i] == N or column[cell_j] == N or diagonal_line1 == N or diagonal_line2 == N:
        print(i + 1)
        break
else:
    print(-1)
