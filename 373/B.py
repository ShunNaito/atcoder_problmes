import math

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
S = input()
start_pos = S.index("A")
move = 0

for char in alphabet[1:]:
    end_pos = S.index(char)
    move += abs(end_pos - start_pos)
    start_pos = end_pos

print(move)
    