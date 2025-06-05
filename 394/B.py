N = int(input())
S = list(input() for _ in range(N))
ans = ""

for i in range(1, 51):
    for j in range(N):
        if i == len(S[j]):
            ans += S[j]
            
print(ans)