def func(i, X, a):
    if i == 0:
        if X == 0:
            return True
        else:
            return False

    # 選ばない場合
    if func(i - 1, X, a): return True
    # 選ぶ場合
    if func(i - 1, X - a[i - 1], a): return True

    return False

n, X = map(int,input().split())
a = []
for _ in range(n):
    a.append(int(input()))

if func(n, X, a):
    print("yes")
else:
    print("no")