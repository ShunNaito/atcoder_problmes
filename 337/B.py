S = input()

i = 0

while i < len(S) and S[i] == "A":
    i += 1

while i < len(S) and S[i] == "B":
    i += 1

while i < len(S) and S[i] == "C":
    i += 1

if i == len(S):
    print("Yes")
else:
    print("No")