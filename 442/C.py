import math

N, M = map(int,input().split())

reseatchers = [[] for _ in range(N)]

for _ in range(M):
    A, B = map(int,input().split())
    reseatchers[A - 1].append(B - 1)
    reseatchers[B - 1].append(A - 1)

ans = []

for i in range(N):
    ans.append(math.comb(N - len(reseatchers[i]) - 1, 3))

print(*ans)


