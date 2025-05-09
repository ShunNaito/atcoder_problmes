import collections
N = int(input())
A = list(map(int,input().split()))
unique_values = [k for k, v in collections.Counter(A).items() if v == 1]
if unique_values:
    print(A.index(max(unique_values)) + 1)
    # max_val = max(unique_values)
    # for index, value in enumerate(A):
    #     if value == max_val:
    #         print(index + 1)
    #         break
else:
    print("-1")
