N, M = map(int,input().split())
W = list(map(int,input().split()))
V = list(map(int,input().split()))
V_max = 100 * N
INF = 10 ** 8 + 1

dp =[[INF] * (V_max + 1) for _ in range(N + 1)]
dp[0][0] = 0

for i in range(N):
    for j in range(V_max + 1):
        if dp[i][j] == INF:
            continue
        # ボールを入れない場合
        dp[i + 1][j] = min(dp[i + 1][j], dp[i][j])
        # ボールを入れる場合
        if dp[i][j] + W[i] <= M and j + V[i] <= V_max:
            dp[i + 1][j + V[i]] = dp[i][j] + W[i]

for i in range(V_max, -1, -1):
    if dp[N][i] != INF:
        print(i)
        break
