H, W = map(int,input().split())

S = list(input() for _ in range(H))
# TODO:input list(list)のスニペットを追加する
# 今回は使用しなくても問題ないが、あって損はなさそう
# 使用するシーンを検索してみても良いし、stringは書き換えれないから
# 値を書き換えるようなケースで使える

a, b, c, d = 1000, 0, 1000, 0

for i in range(H):
    for j in range(W):
        if S[i][j] == "#":
            a = min(i, a)
            b = max(i, b)
            c = min(j, c)
            d = max(j, d)

for i in range(a, b + 1):
    for j in range(c, d + 1):
        if S[i][j] == ".":
            print("No")
            exit()

print("Yes")




