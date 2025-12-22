T = int(input())

for _ in range(T):
    N = int(input())
    total_Pn = 0
    WP = []
    for _ in range(N):
        W, P = map(int,input().split())
        total_Pn += P
        WP.append(W + P)
    WP.sort()
    ans = 0
    total_WPa = 0
    for i in range(N):
        total_WPa += WP[i]
        if total_WPa > total_Pn:
            break
        ans += 1
    print(ans)

