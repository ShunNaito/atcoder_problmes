N = int(input())
A = list(map(int,input().split()))

ans = []

order = {}

for i in range(N):
    order[A[i]] = i + 1

i = -1
for _ in range(N):
    ans.append(order[i])
    i = order[i]

print(*ans)

