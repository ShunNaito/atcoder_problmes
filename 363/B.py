N, T, P = map(int,input().split())

L = list(map(int,input().split()))

for i in range(100):
    M = [x + i for x in L]
    people = [x >= T for x in M]
    if sum(people) >= P:
        print(i)
        break
