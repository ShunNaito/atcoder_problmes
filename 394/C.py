S = list(input())

# while "WA" in S:
#     S = S.replace("WA", "AC")

for i in range(len(S)):
    if S[i] == "A" and S[i-1] == "W":
        S[i] = "C"
        j = 1
        while S[i-j] == "W" and i-j >= 0:
            S[i-j] = "C"
            j += 1
        S[i-j+1] = "A"

print("".join(S))