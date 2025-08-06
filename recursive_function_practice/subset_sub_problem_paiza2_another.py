# https://paiza.jp/works/mondai/dp_primer/dp_primer_partial_sums_step0

def func(i, total):
    if i == n:
        if total == X:
            return 1
        else:
            return 0

    # 選ばない場合
    return func(i + 1, total) + func(i + 1, total + a[i])

n, X = map(int,input().split())
a = []
for _ in range(n):
    a.append(int(input()))

total = 0
print(func(0, total) % 1000000007)