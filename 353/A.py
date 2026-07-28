N = int(input())
H = list(map(int,input().split()))

first = H[0]
ans = 1

for i in range(1, N):
    if H[i] > first:
        ans = i + 1
        break

if ans != 1:
    print(ans)
else:
    print(-1)