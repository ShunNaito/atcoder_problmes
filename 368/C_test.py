N = int(input())
H = list(map(int,input().split()))

ans = 0

for i in range(N):
    j = 0
    while H[i] > 0:
        j += 1
        if j % 3 == 0:
            H[i] -= 3
        else:
            H[i] -= 1
    ans += j
    print(ans)

print(ans)
