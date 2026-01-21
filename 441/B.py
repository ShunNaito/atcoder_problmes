N, M = map(int,input().split())
S = input()
T = input()
Q = int(input())

for _ in range(Q):
    w = input()
    for i in range(len(w)):
        # print(w[i])
        if w[i] in S and not w[i] in T:
            print("Takahashi")
            break
        elif not w[i] in S and w[i] in T:
            print("Aoki")
            break
    else:
        print("Unknown")
        