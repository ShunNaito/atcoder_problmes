N, Q = map(int,input().split())

L = 0
R = 1
ans = 0

def move(current, ng, direction):
    add = 0
    while (current + direction * add) % N != T:
        if (current + direction * add) % N == ng:
            return 0
        add += 1
    else:
        return add

for _ in range(Q):
    H, T = input().split()
    T = int(T) - 1

    if H == "L":
        current = L
        ng = R
        L = T
    else:
        current = R
        ng = L
        R = T
    
    ans += move(current, ng, 1)
    ans += move(current, ng, -1)

print(ans)
