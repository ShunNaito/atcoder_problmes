N, X = map(int,input().split())
A = list(map(int,input().split()))
A.sort()

# X-（Aの合計）がAの最大よりも高い場合-1
# X-（Aの合計）がmax(A)以下の場合、X-Aの合計、そうでない場合-1
# X-（Aの合計）がmin(A)以上の場合、X-Aの合計、そうでない場合0
# XがAの合計よりも高い場合、
# Aの長さが3以上の場合？
# 2の場合だと差が最小値になる？
# Nが最小になる場合、すなわち必要な値が最小値以下の場合0
# Nが最大になる場合、すなわち必要な値が最大値の場合
# 必要な値が最大値よりも高い場合-1
# 上記以外の場合X-Aの合計
if len(A) == 2:
    if X - min(A) <= 0:
        print("0")
    elif X > max(A):
        print("-1")
    else:
        print(X)
    exit()

if X - sum(A[1:-1]) > max(A):
    print("-1")
elif X - sum(A[1:-1]) - min(A) <= 0:
    print("0")
else:
    print(X - sum(A[1:-1]))
