N, M, Q = map(int,input().split())
can_view = [set() for _ in range(N)]
can_view_all = [False] * N

for _ in range(Q):
    query = list(map(int,input().split()))
    if query[0] == 1:
        can_view[query[1] - 1].add(query[2])
    elif query[0] == 2:
        can_view_all[query[1] - 1] = True
    elif query[0] == 3:
        if query[2] in can_view[query[1] - 1] or can_view_all[query[1] - 1]:
            print("Yes")
        else:
            print("No")
