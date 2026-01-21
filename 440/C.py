T = int(input())

for _ in range(T):
    N, W = map(int,input().split())
    C = list(map(int,input().split()))
    C_circle = [0] * 2 * W
    for i in range(N):
        C_circle[i % (2 * W)] += C[i]
    total_C = 0
    for i in range(W):
        total_C += C_circle[i]
    ans = total_C
    for i in range(1, 2 * W):
        total_C -= C_circle[i - 1]
        total_C += C_circle[(i + (W - 1)) % (2 * W)]
        ans = min(ans, total_C)
    print(ans)
        