# https://zenn.dev/fjnkt98/articles/b1562b574abc80
# https://atcoder.jp/contests/dp/tasks/dp_d

N, W = map(int,input().split())
w = [0] * N
v = [0] * N

for i in range(N):
    w[i], v[i] = map(int,input().split())

dp = [[0] * (W + 1) for _ in range(N + 1)]

for i in range(N):
    for j in range(W + 1):
        if j < w[i]:
            dp[i + 1][j] = dp[i][j]
        else:
            dp[i + 1][j] = max(dp[i][j], dp[i][j - w[i]] + v[i])

print(max(dp[N]))
