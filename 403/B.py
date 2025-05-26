T = input()
U = input()

for i in range(len(T) - len(U) + 1):
    for j in range(len(U)):
        if T[i+j] != U[j] and T[i+j] != "?":
            break
    else:
        print("Yes")
        exit()

print("No")