N, Q = map(int,input().split())
A = list(map(int,input().split()))
black = set()
discount = 0
consecutive = False

for i in range(Q):
    query = A[i]
    if query in black:
        black.remove(query)
        if query - 1 in black:
            discount += 1
        if query + 1 in black:
            discount += 1
    else:
        if query - 1 in black:
            discount -= 1
        if query + 1 in black:
            discount -= 1
        black.add(query)
    # 以下、TLE
    # consecutivbe_black = list(black)
    # consecutive = False
    # for j in range(len(consecutivbe_black)):
    #     if j == 0:
    #         consecutive = True
    #         continue
    #     elif consecutivbe_black[j] - 1 == consecutivbe_black[j - 1]:
    #         if consecutive:
    #             discount -= 1
    #         consecutive = True
        # if j == len(consecutivbe_black) - 1:
        #     continue
        # else:
        #     consecutive = False
    # print(consecutivbe_black, discount)
    # print(black, discount)
    print(len(black) + discount)