# https://qiita.com/drken/items/23a4f604fa3f505dd5ad

def func(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return func(n - 1) + func(n - 2)
    
for i in range(0, 11):
    ans = func(i)
    print(ans)