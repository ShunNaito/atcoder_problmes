N, M = map(int,input().split())

tarou = set()

for i in range(M):
    A, B = input().split()
    if B == "F":
        print("No")
    else:
        if A not in tarou:
            print("Yes")
            tarou.add(A)
        else:
            print("No")



