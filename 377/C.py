N, M = map(int,input().split())

pieces = set()

directions = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]

for _ in range(M):
    a, b = map(int,input().split())
    a, b = a - 1, b - 1
    pieces.add((a, b))
    for dx, dy in directions:
        if 0 <= a + dx < N and 0 <= b + dy < N:
            pieces.add((a + dx, b + dy))

print(N * N - len(pieces))
