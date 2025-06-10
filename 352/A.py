N, X, Y, Z = map(int,input().split())

if Y > X:
    step = 1
else:
    step = -1

for i in range(X, Y, step):
    if i == Z:
        print("Yes")
        break
else:
    print("No")

