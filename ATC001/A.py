import sys
sys.setrecursionlimit(1000000000)

H, W = map(int,input().split())
c = [list(input()) for _ in range(H)]
# 現在地を求める
for i in range(H):
    for j in range(W):
        if c[i][j] == "s":
            current_y, current_x = i, j
reachable = "No"


def search(y, x):
    # 範囲外
    if y < 0 or y >= H or x < 0 or x >= W:
        return
    # 一度通っているもしくは壁
    if c[y][x] == "*" or c[y][x] == "#":
        return
    if c[y][x] == "g":
        global reachable
        reachable = "Yes"
        return
    
    c[y][x] = "*"

    search(y + 1, x) # up
    search(y, x + 1) # right
    search(y - 1, x) # under
    search(y, x - 1) # left

search(current_y, current_x)

# for i in c:
#     print(*i)

print(reachable)