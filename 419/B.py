Q = int(input())
bag = []

for i in range(Q):
    query = list(map(int,input().split()))
    if len(query) == 2:
        x = query[1]
        bag.append(x)
        bag.sort()
    else:
        ans = bag.pop(0)
        print(ans)
