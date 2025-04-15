N = input()

for i in range(1, len(N)):
    if N[i-1] > N[i]:
        continue
    else:
        print("No")
        break
else:
    print("Yes")

