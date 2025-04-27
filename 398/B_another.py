import collections

A = list(map(int,input().split()))

c = collections.Counter(A).most_common()
if len(c) == 1:
    print("No")
    exit()

if c[0][1] >= 3 and c[1][1] >= 2:
    print("Yes")
else:
    print("No")
