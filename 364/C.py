N, X ,Y = map(int,input().split())

A = list(map(int,input().split()))
B = list(map(int,input().split()))

A.sort(reverse=True)
B.sort(reverse=True)

min_A = N
min_B = N
sum_A = 0
sum_B = 0

for i in range(N):
    sum_A += A[i]
    if sum_A > X:
        min_A = i + 1
        break

for i in range(N):
    sum_B += B[i]
    if sum_B > Y:
        min_B = i + 1
        break

print(min(min_A, min_B))