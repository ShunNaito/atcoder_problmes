N, R = map(int,input().split())
L = list(map(int,input().split()))
ans = 0

if 0 in L:
    left = L.index(0)
    left = min(left, R)
else:
    print(ans)
    exit()

# print(left)
for i in range(left, R):
    # print(i)
    if L[i] == 1:
        ans += 1
        L[i] = 0

L_reversed = L[::-1]
right = N - 1 - L_reversed.index(0)
# print(right)
for i in range(left, right + 1):
    if L[i] == 0:
        ans += 1
    else:
        ans += 2

# print(L, ans)
print(ans)