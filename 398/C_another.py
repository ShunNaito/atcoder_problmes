import collections
N = int(input())
A = list(map(int,input().split()))
unique_values = [k for k, v in collections.Counter(A).items() if v == 1]
# indexとvalueの組のリストを作る
if unique_values:
    max_val = max(unique_values)
    uniqueness = [(index + 1, value) for index, value in enumerate(A) if value == max_val]
    print(uniqueness[0][0])
else:
    print("-1")
