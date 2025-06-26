N, T, A = map(int,input().split())

rest = N - T - A

if T >= A:
    A += rest
    if A > T:
        print("No")
    else:
        print("Yes")
else:
    T += rest
    if T > A:
        print("No")
    else:
        print("Yes")