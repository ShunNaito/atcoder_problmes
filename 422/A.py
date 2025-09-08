S = input()

i = int(S[0])
j = int(S[2])

if j < 8:
    print(str(i) + S[1] + str((j + 1)))
elif j == 8:
    print(str(i + 1) + S[1] + "1")
