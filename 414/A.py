N, L, R = map(int,input().split())
ans = 0

for _ in range(N):
    X, Y = map(int,input().split())
    if X <= L and Y >= R:
        ans += 1

print(ans)