H = int(input())

i = 0
plant = 0

while plant <= H:
    plant += 2 ** i
    i += 1

print(i)