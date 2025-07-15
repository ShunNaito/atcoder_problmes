M = int(input())
A = []

for i in range(20):
    for j in range(10, -1, -1):
        if M >= 3 ** j:
            M -= 3 ** j
            A.append(j)
            break
    if M == 0:
        break

print(len(A))
print(*A)
