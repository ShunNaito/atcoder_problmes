N = int(input())
x = 0
y = 0

while True:
    if not (N / 2).is_integer():
    # if N % 2 != 0:
        break
    else:
        N = N / 2

while True:
    if not (N / 3).is_integer():
    # if N % 3 != 0:
        break
    else:
        N = N / 3

if N == 1:
    print("Yes")
else:
    print("No")
