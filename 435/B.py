N = int(input())
A = list(map(int,input().split()))
ans = 0

for l in range(N):
    for r in range(l, N):
        total = sum(A[l:r + 1])
        for r2 in range(l, r + 1):
            if total % A[r2] == 0:
                break
                # print(l + 1, r + 1, total, A[r])
        else:
            ans += 1

print(ans)
