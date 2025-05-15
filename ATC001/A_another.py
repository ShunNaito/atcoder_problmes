import sys
sys.setrecursionlimit(1000000000)

def search(y, x):
    # 範囲外
    if y < 0 or y >= H or x < 0 or x >= W:
        return
    # 一度通っているもしくは壁
    elif c[y][x] == "#":
        return
    elif visited[y][x]:
        return
    # elif c[y][x] == "g":
    #     global reachable
    #     reachable = "Yes"
    #     return
    
    # c[y][x] = "*"
    visited[y][x] = True

    search(y + 1, x) # up
    search(y, x + 1) # right
    search(y - 1, x) # under
    search(y, x - 1) # left

H, W = map(int,input().split())
c = [list(input()) for _ in range(H)]
visited = [[False]*W for _ in range(H)]
# reachable = "No"

# 現在地を求める
for i in range(H):
    for j in range(W):
        if c[i][j] == "s":
            start = i, j
        if c[i][j] == "g":
            goal = i, j
        
search(start[0], start[1])

if visited[goal[0]][goal[1]]:
    print("Yes")
else:
    print("No")

# for i in c:
#     print(*i)

# print(reachable)