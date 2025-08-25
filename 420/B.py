N, M = map(int,input().split())
S = list(input() for _ in range(N))
point = [0] * N

for i in range(M):
    x = 0
    y = 0
    point_x_idx = []
    point_y_idx = []
    for j in range(N):
        if S[j][i] == '0':
            x += 1
            point_x_idx.append(j)
        else:
            y += 1
            point_y_idx.append(j)
    if x == 0 or y == 0:
        for k in range(N):
            point[k] += 1
    elif x < y:
        for idx in point_x_idx:
            point[idx] += 1
    else:
        for idx in point_y_idx:
            point[idx] += 1

max_point = max(point)
ans = []

for i in range(N):
    if point[i] == max_point:
        ans.append(i + 1)

print(*ans)