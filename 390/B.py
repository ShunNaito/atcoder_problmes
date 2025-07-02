# 公比を求めて算出することができない理由
# https://qiita.com/mod_poppo/items/dd2ac0af80993751ee5a
# >>> 1 / 49 * 49 == 1
# False
N = int(input())
A = list(map(int,input().split()))

for i in range(N - 2):
    if A[i + 1] ** 2 != A[i] * A[i + 2]:
        print("No")
        break
else:
    print("Yes")
