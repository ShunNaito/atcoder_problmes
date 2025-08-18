Q = int(input())
queue = []

for i in range(Q):
    query = list(map(int,input().split()))
    if query[0] == 1:
        x = query[1]
        queue.append(x)
    else:
        print(queue.pop(0))
