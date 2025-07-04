H, W, N = map(int,input().split())
direction = [(-1, 0), (0, 1), (1, 0), (0, -1)]
grid = [["."] * W for _ in range(H)]
current_position = [0, 0]
current_direction_index = 0

for _ in range(N):
    if grid[current_position[0]][current_position[1]] == ".":
        color = "#"
        rotation = 1
    else:
        color = "."
        rotation = -1
    grid[current_position[0]][current_position[1]] = color
    current_direction_index = (current_direction_index + rotation) % 4
    current_position[0] = (current_position[0] + direction[current_direction_index][0]) % H
    current_position[1] = (current_position[1] + direction[current_direction_index][1]) % W

for i in range(H):
    print(*grid[i], sep="")
