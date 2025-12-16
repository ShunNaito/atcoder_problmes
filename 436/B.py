N = int(input())

a = [[0] * N for _ in range(N)]

r = 0
c = (N - 1) // 2
k = 1
a[r][c] = k

# print(a)

for _ in range(N * N - 1):
    if a[(r - 1) % N][(c + 1) % N] == 0:
        a[(r - 1) % N][(c + 1) % N] = k + 1
        r = (r - 1) % N
        c = (c + 1) % N
    else:
        a[(r + 1) % N][c] = k + 1
        r = (r + 1) % N
        # c = c
    k = k + 1

for i in range(N):
    print(*a[i])
