from collections import deque

Q = int(input())
snakes = deque()
snakes_head = deque()
snakes_len = 0
remove_snakes_len = 0

for _ in range(Q):
    query = list(map(int,input().split()))

    if query[0] == 1:
        snakes.append(query[1])
        snakes_head.append(snakes_len)
        snakes_len += query[1]
    elif query[0] == 2:
        remove_snakes_len += snakes.popleft()
        snakes_head.popleft()
    else:
        print(snakes_head[query[1] - 1] - remove_snakes_len)

