import itertools

N, K, X = map(int,input().split())
S = []
for _ in range(N):
    S.append(input())

f = list(itertools.product(S, repeat=K))
f = sorted(["".join(i) for i in f])
print(f[X - 1])