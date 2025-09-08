T = int(input())

for _ in range(T):
    a, b, c = map(int,input().split())
    if a == 0 or c == 0:
        print(0)
    else:
        minimum = min(a, c)
        # a -= minimum
        # c -= minimum
        # total = max(a, b, c)
        total = a + b + c
        total = total // 3
        ans = min(total, minimum)
        print(ans)
        # if total >= minimum:
        #     print(minimum)
        # else:
        #     print(total)
