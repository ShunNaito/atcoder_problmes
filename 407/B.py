X, Y = map(int,input().split())
match_counter = 0

for i in range(1, 7):
    for j in range(1, 7):
        if i + j >= X or abs(i - j) >= Y:
            match_counter += 1

print(match_counter / 36)