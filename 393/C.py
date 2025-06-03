N, M = map(int,input().split())
side = [set() for _ in range(N + 1)]
ans = 0

for _ in range(M):
    u, v = map(int,input().split())
    if u == v:
        ans += 1
        continue
    if v in side[u]:
        ans += 1
    else:
        side[u].add(v)
        side[v].add(u)

print(ans)
