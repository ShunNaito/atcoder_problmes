N, Q = map(int,input().split())

T = list(map(int,input().split()))

teeth = [True] * N

for i in range(Q):
    j = T[i] - 1
    if teeth[j]:
        teeth[j] = False
    else:
        teeth[j] = True

ans = 0

for i in range(N):
    if teeth[i]:
        ans += 1

print(ans)