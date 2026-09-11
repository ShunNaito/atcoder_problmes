N, M = map(int,input().split())
A = list(map(int,input().split()))
B = list(map(int,input().split()))

A.sort()
B.sort()

ans = []
j = 0

for i in range(M):
    while j < N:
        if A[j] >= B[i]:
            ans.append(A[j])
            j += 1
            break
        j += 1

if len(ans) == M:
    print(sum(ans))
else:
    print(-1)
