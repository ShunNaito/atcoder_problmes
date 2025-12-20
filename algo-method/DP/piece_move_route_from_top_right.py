N = int(input())
A = [list(map(int,input().split())) for _ in range(N)]
dp = [[0] * N for _ in range(N)]
dp[0][N - 1] = A[0][N - 1]

for i in range(N):
    for j in range(N - 1, -1, -1):
        candidate = []
        if i == 0 and j == N - 1:
            continue
        if i > 0:
            candidate.append(dp[i - 1][j])
        if j < N - 1:
            candidate.append(dp[i][j + 1])
        dp[i][j] = min(candidate) + A[i][j]

print(dp[N - 1][0])