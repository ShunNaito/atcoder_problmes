N = input()

conditions = [0] * 3

for num in N:
    if num == "1":
        conditions[0] += 1
    elif num == "2":
        conditions[1] += 1
    elif num == "3":
        conditions[2] += 1

if conditions[0] == 1 and conditions[1] == 2 and conditions[2] == 3:
    print("Yes")
else:
    print("No")
