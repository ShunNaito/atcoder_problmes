N = int(input())
A = [list(map(int,input().split())) for _ in range(N)]
dp = [[0] * N for _ in range(N)]
dp[0][0] = A[0][0]

for i in range(N):
    for j in range(N):
        candidate = [0]
        if i > 0:
            candidate.append(dp[i - 1][j])
        if j > 0:
            candidate.append(dp[i][j - 1])
        dp[i][j] = max(candidate) + A[i][j]

print(dp[N - 1][N - 1])