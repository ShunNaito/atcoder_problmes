N, Q = map(int,input().split())
S = list(input())
counter = 0
ABC = [False] * len(S)

for i in range(len(S) - 2):
    if S[i] == "A" and S[i + 1] == "B" and S[i + 2] == "C":
        ABC[i] = True
        ABC[i + 1] = True
        ABC[i + 2] = True
        counter += 1

# print(counter, ABC)

for _ in range(Q):
    X, C = input().split()
    X = int(X)
    if ABC[X - 1]:
        if S[X - 1] == "A":
            ABC[X - 1] = False
            ABC[X] = False
            ABC[X + 1] = False
        elif S[X - 1] == "B":
            ABC[X - 1] = False
            ABC[X - 2] = False
            ABC[X] = False
        elif S[X - 1] == "C":
            ABC[X - 1] = False
            ABC[X - 2] = False
            ABC[X - 3] = False
        counter -= 1
    if X + 1 <= N - 1 and C == "A" and S[X] == "B" and S[X + 1] == "C":
            ABC[X - 1] = True
            ABC[X] = True
            ABC[X + 1] = True
            counter += 1
    if 0 <= X - 2 and X <= N - 1 and C == "B" and S[X - 2] == "A" and S[X] == "C":
            ABC[X - 1] = True
            ABC[X - 2] = True
            ABC[X] = True
            counter += 1
    if 0 <= X - 3 and C == "C" and S[X - 3] == "A" and S[X - 2] == "B":
            ABC[X - 1] = True
            ABC[X - 2] = True
            ABC[X - 3] = True
            counter += 1
    S[X - 1] = C

    # print(ABC)
    print(counter)