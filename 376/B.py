N, Q = map(int,input().split())

# ring = [i for i in range(N)]
L = 0
R = 1
ans = 0

for _ in range(Q):
    H, T = input().split()
    T = int(T) - 1

    # print(L, R)

    if H == "L":
        position = L
        ng = R
    else:
        position = R
        ng = L

    add = 0
    while position != T:
        if position == ng:
            if H == "L":
                position = L
            else:
                position = R
            break
        position = (position + 1) % N
        add += 1
    else:
        if H == "L":
            L = position
        else:
            R = position
        ans += add

    add = 0
    while position != T:
        # print(position, ng)
        if position == ng:
            break
        position = (position - 1) % N
        add += 1
    else:
        if H == "L":
            L = position
        else:
            R = position
        ans += add

    # print(ans)

print(ans)
