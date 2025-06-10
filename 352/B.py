S = input()
T = input()
start = 0

for A in S:
    for i in range(start, len(T)):
        if A == T[i]:
            print(i + 1)
            start = i + 1
            break
