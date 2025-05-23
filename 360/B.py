S, T = input().split()

for i in range(1, len(S)):
    splitted_S = []
    for j in range(0, len(S), i):
        splitted_S.append(S[j:j + i])
    for k in range(i):
        combined_S = ""
        for l in range(len(splitted_S)):
            if len(splitted_S[l]) < i and len(splitted_S[l]) - k <= 0:
                continue
            combined_S += splitted_S[l][k]
        # print(combined_S)
        if combined_S == T:
            print("Yes")
            exit()
else:
    print("No")