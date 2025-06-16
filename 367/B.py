# 参考：float型の値がintに変換できるか判定する
# https://note.nkmk.me/python-check-int-float/#float0-floatis_integer
X = float(input())
if X.is_integer():
    X = int(X)
print(X)
