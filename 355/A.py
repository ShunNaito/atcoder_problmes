A, B = map(int,input().split())

suspects = [1, 2, 3]

if A == B:
    print(-1)
else:
    for suspect in suspects:
        if suspect != A and suspect != B:
            print(suspect)
