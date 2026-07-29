T = int(input())

for _ in range(T):
    N, H = map(int,input().split())
    goals = [True] * N
    # t, l, u = 0, 1, 1
    t, l, u = [0], [H], [H]
    for i in range(N):
        t_i, l_i, u_i = map(int,input().split())
        bottom = max(l[i] - t_i + t[i], 1)
        top = u[i] + t_i - t[i]
        if l_i > top or u_i < bottom:
            goals[i] = False
        t.append(t_i)
        l.append(max(bottom, l_i))
        u.append(min(u_i, top))
    if all(goals):
        print("Yes")
    else:
        print("No")

