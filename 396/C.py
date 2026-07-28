N, M = map(int,input().split())

B = list(map(int,input().split()))
W = list(map(int,input().split()))

B.sort(reverse=True)
W.sort(reverse=True)

i = 0
ans = 0
while i < N and B[i] >= 0:
    ans += B[i]
    i += 1
# print(ans)

j = 0
while j < M and W[j] >= 0 and j < i:
    ans += W[j]
    j += 1
# print(ans)

while i < N and j < M and j <= i and W[j] + B[i] >= 0:
    ans += W[j] + B[i]
    i += 1
    j += 1

print(ans)
    