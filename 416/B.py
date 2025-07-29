S = input()
can_add_circle = True
T = ""

for i in range(len(S)):
    if S[i] == "#":
        T += S[i]
        can_add_circle = True
    elif can_add_circle:
        T += "o"
        can_add_circle = False
    else:
        T += S[i]

print(T)