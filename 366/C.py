Q = int(input())
x = [0] * (10 ** 6 + 1)
balls_types_nums = 0

for _ in range(Q):
    query = input().split()
    type_num = query[0]
    # switch文で書けそう
    if type_num == "1":
        x[int(query[1])] += 1
        if x[int(query[1])] == 1:
            balls_types_nums += 1
    elif type_num == "2":
        x[int(query[1])] -= 1
        if x[int(query[1])] == 0:
            balls_types_nums -= 1
    else:
        print(balls_types_nums)
        