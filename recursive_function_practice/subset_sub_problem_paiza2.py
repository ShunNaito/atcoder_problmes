# https://paiza.jp/works/mondai/dp_primer/dp_primer_partial_sums_step0

n, X = map(int,input().split())
a = [] # a = [int(input()) for i in range(n)]
for _ in range(n):
    a.append(int(input()))

dp = [0] * (X + 1)
dp[0] = 1

for i in range(n):
    dp_copy = dp.copy()
    for j in range(X - a[i] + 1):
        # print(dp_copy)
        if dp_copy[j] != 0:
            dp[j + a[i]] += dp_copy[j]

print(dp[X] % 1000000007)