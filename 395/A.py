N = int(input())
A = list(map(int,input().split()))

previous = A[0]
for i in A[1:]:
    if previous >= i:
        print("No")
        break
    previous = i
else:
    print("Yes")
