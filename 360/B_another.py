S, T = input().split()

for w in range(1, len(S)):
    for c in range(w):
        now = ""
        for j in range(c, len(S), w):
            now += S[j]
        if now == T:
            print("Yes")
            exit()

print("No")
