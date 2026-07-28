N, K = map(int,input().split())
A = list(map(int,input().split()))

i = 0
seats = K
ans = 0

while i < N:
    if A[i] <= seats:
        seats -= A[i]
        i += 1
    else:
        seats = K
        ans += 1
else:
    ans += 1

print(ans)