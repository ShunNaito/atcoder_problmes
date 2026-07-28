N = int(input())

A = list(map(int,input().split()))

j = 0
ans = 0

for i in range(N):
    while A[i] / 2 >= A[j]:
        j += 1
    ans += j

print(ans)