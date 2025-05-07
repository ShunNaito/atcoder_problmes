N, L, R = map(int,input().split())
A = list(map(int,input().split()))

for i in A:
    if L <= i <= R:
        print(i)
    elif i < L:
        print(L)
    else:
        print(R)
