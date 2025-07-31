# https://paiza.jp/works/mondai/dp_primer/dp_primer_partial_sums_step0

n, X = map(int,input().split())
a = [] # a = [int(input()) for i in range(n)]
for _ in range(n):
    a.append(int(input()))

dp = [False] * (X + 1)
dp[0] = True

for i in range(n):
    dp_copy = dp.copy()
    for j in range(X - a[i] + 1):
        if dp_copy[j] == True:
            dp[j + a[i]] = True

if dp[X]:
    print("yes")
else:
    print("no")