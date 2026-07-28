# Cpythonで実行しないとTLE、MLEになる
# https://qiita.com/kemuniku/items/1f1537e1df2ac8180d9b
import sys
sys.setrecursionlimit(10 ** 6) 

H, W = map(int,input().split())
S = list(list(input()) for _ in range(H))

direction = [(0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1)]

def move(y, x):
    if S[y][x] != "#":
        return
    else:
        S[y][x] = "."
    for dx, dy in direction:
        y2 = y + dy
        x2 = x + dx
        if y2 < 0 or y2 >= H or x2 < 0 or x2 >= W:
            continue
        else:
            move(y2, x2)

ans = 0

for i in range(H):
    for j in range(W):
        if S[i][j] == "#":
            move(i, j)
            ans += 1

print(ans)
            