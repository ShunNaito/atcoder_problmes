N, Q = map(int,input().split())
pigeon_position = [i for i in range(N)]
pigeons_count = [1] * N
multiple_pigeions_count = 0

for _ in range(Q):
    query = input().split()
    if query[0] == "1":
        P, H = int(query[1]) - 1, int(query[2]) - 1
        if pigeons_count[pigeon_position[P]] == 2:
            multiple_pigeions_count -= 1
        pigeons_count[pigeon_position[P]] -= 1
        pigeon_position[P] = H
        pigeons_count[H] += 1
        if pigeons_count[H] == 2:
            multiple_pigeions_count += 1
    else:
        print(multiple_pigeions_count)
        

