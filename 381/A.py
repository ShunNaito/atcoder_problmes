N = int(input())
S = input()
slash_index = int((len(S) + 1) / 2) - 1
conditions = [False] * 4

one = S[:slash_index]
two = S[slash_index + 1:]

conditions[0] = N % 2 == 1
conditions[1] = all([char == "1" for char in one])
conditions[2] = S[slash_index] == "/"
conditions[3] = all([char == "2" for char in two])

if all(conditions):
    print("Yes")
else:
    print("No")
