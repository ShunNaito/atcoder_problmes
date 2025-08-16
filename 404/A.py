S = input()

for i in range(26):
    letter = chr(ord('a') + i)
    if letter not in S:
        print(letter)
        break