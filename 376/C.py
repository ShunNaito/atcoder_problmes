N = int(input())

A = list(map(int,input().split()))
B = list(map(int,input().split()))

A.sort()
B.sort()

for i in range(N - 1):
    if A[i] > B[i]:
        print(-1)
        exit()

for i in range(N - 1, -1, -1):
    if B[i - 1] < A[i]:
        print(A[i])
        break
else:
    print(A[0])

