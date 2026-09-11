N = int(input())
A = list(map(int,input().split()))

largest = max(A)
second_largest = 0

for i in range(N):
    if A[i] == largest:
        continue
    else:
        second_largest = max(A[i], second_largest)

for i in range(N):
    if A[i] == second_largest:
        print(i + 1)
        break
        