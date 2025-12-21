# https://qiita.com/drken/items/a5e6fe22863b7992efdb#%E5%95%8F%E9%A1%8C-2%E3%83%8A%E3%83%83%E3%83%97%E3%82%B5%E3%83%83%E3%82%AF%E5%95%8F%E9%A1%8C

N, W = map(int,input().split())
weight = [0] * N
value = [0] * N

for i in range(N):
    weight[i], value[i] = map(int,input().split())

dp = [[-1] * (W + 1) for _ in range(N + 1)]
dp[0][0] = 0

for i in range(N):
    for j in range(W + 1):
        if dp[i][j] < 0:
            continue
        dp[i + 1][j] = max(dp[i + 1][j], dp[i][j])
        if j + weight[i] <= W:
            dp[i + 1][j + weight[i]] = dp[i][j] + value[i]

print(max(dp[N]))
