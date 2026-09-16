N, C = map(int,input().split())

T = list(map(int,input().split()))

# pre
last_received = -C
ans = 0

for i in range(N):
    if (T[i] - last_received) >= C:
        ans += 1
        last_received = T[i]

print(ans)
