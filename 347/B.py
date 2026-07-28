S = input()

ans = set()
N = len(S)

for i in range(N):
    for j in range(N - i):
        ans.add(S[j:j + i + 1])

print(len(ans))