B = int(input())
A = 1

while A ** A <= B:
    if A ** A == B:
        print(A)
        break
    A += 1
else:
    print("-1")
