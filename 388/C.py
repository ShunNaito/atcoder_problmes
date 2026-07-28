import bisect

N = int(input())
A = list(map(int,input().split()))
ans = 0

for i in range(N):
    ans += len(A) - bisect.bisect_left(A, A[i] * 2)

print(ans)
