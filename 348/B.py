import math

N = int(input())
point = []

for _ in range(N):
    X, Y = map(int,input().split())
    point.append((X, Y))

for i in range(N):
    max_distance_point = [i + 1, 0]
    for j in range(N):
        if i == j:
            continue
        else:
            distance = math.sqrt((point[i][0] - point[j][0]) ** 2 + (point[i][1] - point[j][1]) ** 2)
            if distance > max_distance_point[1]:
                max_distance_point[0] = j + 1
                max_distance_point[1] = distance
    print(max_distance_point[0])
            