# https://paiza.jp/works/mondai/dp_primer/dp_primer_partial_sums_step0

def func(i, total):
    if i == n:
        if total == X:
            return True
        else:
            return False

    # 選ばない場合
    if func(i + 1, total): return True
    # 選ぶ場合
    if func(i + 1, total + a[i]): return True

    return False

n, X = map(int,input().split())
a = []
for _ in range(n):
    a.append(int(input()))

total = 0
if func(0, total):
    print("yes")
else:
    print("no")