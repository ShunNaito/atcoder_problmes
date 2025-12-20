N, X, Y = map(int,input().split())

A = [-1] * 100
A[0] = X
A[1] = Y

for i in range(2, N):
    A[i] = (A[i - 2] + A[i - 1]) % 100

print(A[N - 1])
