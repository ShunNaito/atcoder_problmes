X, Y = map(int,input().split())
move = Y - X

if move <= 2 and move >= -3:
    print("Yes")
else:
    print("No")

