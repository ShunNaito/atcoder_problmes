H, W, N = map(int,input().split())
row = [set() for _ in range(H)]
column = [set() for _ in range(W)]

for _ in range(N):
    X, Y = map(int,input().split())
    row[X-1].add(Y-1)
    column[Y-1].add(X-1)

Q = int(input())

for _ in range(Q):
    type_num, xy_num = map(int,input().split())
    count = 0
    if type_num == 1:
        print(len(row[xy_num-1]))
        for i in row[xy_num-1]:
            column[i].remove(xy_num-1)
        row[xy_num-1].clear()
    elif type_num == 2:
        print(len(column[xy_num-1]))
        for i in column[xy_num-1]:
            row[i].remove(xy_num-1)
        column[xy_num-1].clear()
