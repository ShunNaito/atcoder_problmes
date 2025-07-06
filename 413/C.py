from collections import deque

Q = int(input())
A = deque()

for i in range(Q):
    query = input().split()
    if query[0] == "1":
        c = int(query[1])
        x = int(query[2])
        A.append([x, c])
    elif query[0] == "2":
        total = 0
        k = int(query[1])
        while len(A) != 0 and A[0][1] <= k:
            A_head = A.popleft()
            total += A_head[0] * A_head[1]
            k -= A_head[1]
        if k > 0:
            total += A[0][0] * k
            A[0][1] -= k
        print(total)
     