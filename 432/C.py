N, X, Y = map(int,input().split())
A = list(map(int,input().split()))

min_A_max_num = min(A) * Y

max_A_min_num = max(A) * X

if min_A_max_num < max_A_min_num:
    print(-1)
    exit()

ans = 0

for i in range(N):
    y = (min_A_max_num - (X * A[i])) // (Y - X)
    if y * Y + (A[i] - y) * X != min_A_max_num:
        print(-1)
        exit()
    else:
        ans += y

print(ans)