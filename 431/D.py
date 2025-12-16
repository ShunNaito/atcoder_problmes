import math

N = int(input())
W = [0] * N
H = [0] * N
B = [0] * N

for i in range(N):
    W[i], H[i], B[i] = map(int,input().split())

max_weight = sum(W)
# total_A = 0

dp = [[0] * (math.ceil(max_weight / 2) + 1) for _ in range(N + 1)]
dp[0][0] = 0

for i in range(N):
    for j in range(max_weight + 1):
        if j > max_weight - j:
            continue
        # if total_A + W[i] > total_B_W - W[i]:
        #     dp[i + 1][j] = dp[i][j]
        # else:
        V = H[i] - B[i]
        # print(V)
        if j - W[i] < 0:
            dp[i + 1][j] = dp[i][j]
        elif dp[i][j - W[i]] + V > dp[i][j]:
            dp[i + 1][j] = dp[i][j - W[i]] + V
            # total_A += W[i]
            # total_B_W -= W[i]
        else:
            dp[i + 1][j] = dp[i][j]

# print(dp)

print(sum(B) + max(dp[N]))

