N, M = map(int,input().split())
W = list(map(int,input().split()))
V = list(map(int,input().split()))

dp =[[-1] * (M + 1) for _ in range(N)]
dp[0][0] = 0
if W[0] <= M:
    dp[0][W[0]] = V[0]

for i in range(1, N):
    for j in range(M + 1):
        dp[i][j] = dp[i - 1][j]
        if j - W[i] >= 0 and dp[i - 1][j - W[i]] != -1:
            dp[i][j] = max(dp[i - 1][j - W[i]] + V[i], dp[i][j])

print(max(dp[N - 1]))
