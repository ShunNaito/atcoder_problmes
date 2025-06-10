N, L = map(int,input().split())
if L % 3:
    print(0)
    exit()
d = list(map(int,input().split()))
cnt = [0] * L
cnt[0] += 1
current = 0

for i in range(N-1):
    current = (current + d[i]) % L
    cnt[current] += 1

ans = 0
for i in range(L // 3):
    ans += cnt[i] * cnt[i + L // 3] * cnt[i + 2 * (L // 3)]

print(ans)
    
