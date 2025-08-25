X, Y = map(int,input().split())

ans = (X + Y) % 12

if ans == 0:
    print(12)
else:
    print(ans)