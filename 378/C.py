N = int(input())
A = list(map(int,input().split()))
A_index = {}

for i in range(N):
    if A[i] not in A_index:
        print("-1")
    else:
        print(A_index[A[i]])
    A_index[A[i]] = i + 1

