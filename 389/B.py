X = int(input())
total = 1

for i in range(1, 21):
    total = total * i
    if total == X:
        print(i)
        break
