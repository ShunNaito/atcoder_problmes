def fibonacci(x):
    if x == 0:
        return X
    elif x == 1:
        return Y
    else:
        return int(str(fibonacci(x - 1) + fibonacci(x - 2))[::-1])

X, Y = map(int,input().split())
ans = fibonacci(9)
print(ans)