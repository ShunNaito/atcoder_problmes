N, M = map(int,input().split())

A = list(map(int,input().split()))
X = [list(map(int,input().split())) for _ in range(N)]
total_X = [0] * M

for i in range(N):
    for j in range(M):
        total_X[j] += X[i][j]

for i in range(M):
    if total_X[i] < A[i]:
        print("No")
        break
else:
    print("Yes")

