N = int(input())
A = list(map(int,input().split()))

l = 0
r = 0
ans = 0

while l < N:
    while r < N:
        # print(0, r, l)
        if r - l == 1:
            d = A[r] - A[l]
            # print(d)
        if r - l >= 2 and A[r] != (A[l] + (r - l) * d):
            # print(r - 1, l)
            ans += (r - 1 - l ) * (r - l) // 2
            break
        r += 1
    else:
        r -= 1
        # print(r, l)
        ans += (r - l) * (1 + (r - l)) // 2
        break
    l = r - 1
    # if l == r:
    #     r += 1
    # elif r - l == 1:
    #     d = A[r] - A[l]
    #     r += 1
    # else:
    #     if A[r] == (A[l] + (r - l + 1) * d):
    #         r += 1
    #     else:
    #         ans += (r - l) * (1 + (r - l)) // 2

print(ans + N)

