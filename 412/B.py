uppercase_letter = [chr(i) for i in range(ord("A"), ord("Z") + 1)]
# uppercase_letter = [chr(i) for i in range(65, 91)]
# uppercase_letter = [i for i in range(65, 91)]
# print(ord("A"), ord("Z"))
# print(uppercase_letter)
# print(chr(65))

S = input()
T = input()
preceding_characters = []
ans = False

for i in range(1, len(S)):
    if S[i] in uppercase_letter:
        preceding_characters.append(S[i - 1])


for i in range(len(preceding_characters)):
    if preceding_characters[i] not in T:
        break
else:
    ans = True

if ans:
    print("Yes")
else:
    print("No")


