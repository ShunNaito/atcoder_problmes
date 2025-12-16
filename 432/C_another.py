# 満たすべき条件
# Pは配る飴の総重量
# mはAの最小値、MはAの最大値
# XM <= P <= Ym
# yi = (P - (X * Ai)) / (Y - X)
# D = Y - X
# yiは整数であることから
# Dで割った際にPと(X * Ai)の余りは等しい

N, X, Y = map(int,input().split())
A = list(map(int,input().split()))

m = min(A)
M = max(A)
D = Y - X
r = X * A[0] % D
P = D * ((Y * m) // D) + r

if not (X * M <= P <= Y * m):
    print(-1)
    exit()

for i in range(N):
    if (X * A[i]) % D != r:
        print(-1)
        exit()

ans = 0
for i in range(N):
    ans += (P - X * A[i]) // D

print(ans)
