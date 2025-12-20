N = int(input())
S = list(list(input()) for _ in range(N))
dp = [[0] * N for _ in range(N)]
dp[0][0] = 1

for i in range(N):
    for j in range(N):
        if i > 0 and S[i][j] == ".":
            dp[i][j] += dp[i - 1][j]
        if j > 0 and S[i][j] == ".":
            dp[i][j] += dp[i][j - 1]

print(dp[N - 1][N - 1])