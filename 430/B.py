N, M = map(int,input().split())

S = list(input() for _ in range(N))
patterns = set()

for i in range(N - M + 1):
    for j in range(N - M + 1):
        S2 = S[i:i+M]
        result = ""
        for k in range(M):
            result += S2[k][j:j+M]
        patterns.add(result)

print(len(patterns))