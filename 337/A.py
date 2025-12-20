N = int(input())
total_X = 0
total_Y = 0

for _ in range(N):
    X, Y = map(int,input().split())
    total_X += X
    total_Y += Y

if total_X > total_Y:
    print("Takahashi")
elif total_X == total_Y:
    print("Draw")
else:
    print("Aoki")