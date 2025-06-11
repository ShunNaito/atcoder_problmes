A = []

while True:
    num = int(input())
    A.append(num)
    if num == 0:
        break

A.reverse()

for i in range(len(A)):
    print(A[i])
