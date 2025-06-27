from itertools import zip_longest

N = int(input())
zeros = ["0"] * N
ones = ["1"] * (N + 1)
ans = []

for one, zero in zip_longest(ones, zeros):
    ans.append(one)
    if zero:
        ans.append(zero)

print("".join(ans))
