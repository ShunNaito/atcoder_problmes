# 0から100まで順に突っ込んで合計がX以上であれば終わり

N, X = map(int,input().split())
A = list(map(int,input().split()))

for i in range(0, 101):
    if sum(sorted(A + [i])[1:-1]) >= X:
        print(i)
        break
else:
    print("-1")
