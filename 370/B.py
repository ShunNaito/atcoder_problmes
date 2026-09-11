N = int(input())

A = []

for _ in range(N):
    A.append(list(map(lambda x: int(x) - 1,input().split())))

ans = 0

for i in range(N):
    ans = A[max(ans, i)][min(ans, i)]

print(ans + 1)