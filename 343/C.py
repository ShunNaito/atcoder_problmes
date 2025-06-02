N = int(input())
candidate = []

for i in range(1, 1000000):
    if i ** 3 > N:
        break
    candidate.append(i**3)

candidate.sort(reverse=True)
    
for num in candidate:
    A = str(num)
    L = 0
    R = len(A) - 1
    while R > L:
        if A[L] != A[R]:
            break
        L += 1
        R -= 1
    else:
        print(A)
        exit()