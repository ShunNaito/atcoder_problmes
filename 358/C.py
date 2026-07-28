import itertools

N, M = map(int,input().split())
S = list(input() for _ in range(N))
S_bin = []

all_flavors = int("1" * M, 2)

for i in range(N):
    S_bin_i = []
    for j in range(M):
        if S[i][j] == "o":
            S_bin_i.append("1")
        else:
            S_bin_i.append("0")
    S_bin.append(int("".join(S_bin_i), 2))

ans = M

for i in range(1, 2 ** N):
    pattern = []
    for j in range(N):
        if ((i >> j) & 1):
            pattern.append(S_bin[j])
    x = pattern[0]
    for k in range(1, len(pattern)):
        x = x | pattern[k]
    if x == all_flavors:
        ans = min(ans, len(pattern))

print(ans)