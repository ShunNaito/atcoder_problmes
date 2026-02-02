N, K = map(int,input().split())
ans = 0
mame = 0

while mame < K:
    mame = mame + N + ans
    ans += 1

print(ans - 1)
