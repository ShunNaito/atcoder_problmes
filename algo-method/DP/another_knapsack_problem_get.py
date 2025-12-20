N, M = map(int,input().split())
W = list(map(int,input().split()))
V = list(map(int,input().split()))
INF = 10 ** 8 + 1
max_V = 100 * N

dp =[[INF] * (max_V + 1) for _ in range(N)]
dp[0][0] = 0
if W[0] <= M:
    dp[0][V[0]] = W[0]

for i in range(1, N):
    for j in range(max_V + 1):
        dp[i][j] = dp[i - 1][j]
        if j - V[i] >= 0 and dp[i - 1][j - V[i]] != -1 and dp[i - 1][j - V[i]] + W[i] <= M:
            dp[i][j] = min(dp[i - 1][j - V[i]] + W[i], dp[i][j])

for i in range(max_V, -1, -1):
    if dp[N - 1][i] != INF:
        print(i)
        break
