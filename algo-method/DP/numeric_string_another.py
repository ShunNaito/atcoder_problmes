def func(N):
    if N == 0:
        return X
    elif N == 1:
        return Y
    else:
        return (func(N - 2) + func(N - 1)) % 100


N, X, Y = map(int,input().split())

print(func(N - 1))

