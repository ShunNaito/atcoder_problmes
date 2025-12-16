N, M = map(int,input().split())

blocks = set()

for _ in range(M):
    R, C = map(int,input().split())
    exist = False
    for i in range(2):
        for j in range(2):
            if (R + i, C + j) in blocks:
                exist = True
    if not exist:
        for i in range(2):
            for j in range(2):
                blocks.add((R + i, C + j))

print(len(blocks) // 4)
