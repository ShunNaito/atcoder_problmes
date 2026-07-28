N = int(input())

A = list(map(int,input().split()))

i = 0
ans = []

while i < N:
    if A[i] - 1 == i:
        i += 1
    else:
        ans.append((i + 1, A[i]))
        tmp = A[A[i] - 1] 
        A[A[i] - 1] = A[i]
        A[i] = tmp

K = len(ans)
print(K)

for i in range(K):
    print(*ans[i])