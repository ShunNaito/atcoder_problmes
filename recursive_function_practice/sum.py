# https://qiita.com/drken/items/23a4f604fa3f505dd5ad
# n以下の正の整数の総和を計算するプログラム

def func(n):
    if n == 1:
        return 1
    else:
        return n + func(n - 1)
    
ans = func(10)
print(ans)