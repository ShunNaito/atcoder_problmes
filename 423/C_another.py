N, R = map(int,input().split())
L = list(map(int,input().split()))
ans = 0

if 0 in L:
    left = L.index(0)
    left = min(left, R)
else:
    print(ans)
    exit()

L_reversed = L[::-1]
right = N - 1 - L_reversed.index(0)
right = max(right, R - 1)
# print(left, right)
for i in range(left, right + 1):
    if L[i] == 0:
        ans += 1
    else:
        ans += 2

# print(L, ans)
print(ans)