N = int(input())
A = list(map(int,input().split()))
ans = 0
i_Ai = {}

for i in range(N):
    i_Ai[i + A[i]] = i_Ai.get(i + A[i], 0) + 1

for j in range(N):
    ans += i_Ai.get(j - A[j], 0)

print(ans)