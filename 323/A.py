S = input()

for i, S_i in enumerate(S):
    if (i+1) % 2 == 0:
        if S_i !="0":
            print("No")
            break
else:
    print("Yes")

