import collections

A = list(map(int,input().split()))

c = collections.Counter(A)
# 以下の条件を満たすもの
# カードが2種類以上4種類以下
# OK カードが2種類の場合、5枚、2枚
# OK カードが2種類の場合、4枚、3枚
# NG カードが3種類の場合、5枚、1枚、1枚
# OK カードが4種類の場合、4枚、2枚、1枚、1枚
# OK カードが3種類の場合、3枚、2枚、2枚
# OK カードが3種類の場合、3枚、3枚、1枚
# OK カードが4種類の場合、3枚、2枚、1枚、1枚
# NG カードが4種類の場合、2枚、2枚、2枚、1枚

# 最低3枚以上ある要素が存在し、2枚以上あるものが2つ以上ある
if any([i >= 3 for i in c.values()]) and len([i for i in c.values() if i >= 2]) >= 2:
    print("Yes")
else:
    print("No")
