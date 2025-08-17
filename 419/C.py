import math
N = int(input())
max_R = 0
min_R = 10 ** 9 + 1
max_C = 0
min_C = 10 ** 9 + 1

for _ in range(N):
    R, C = map(int,input().split())
    if R > max_R:
        max_R = R
    if R < min_R:
        min_R = R
    if C > max_C:
        max_C = C
    if C < min_C:
        min_C = C
    # print(max_R, min_R, max_C, min_C)
ans = math.ceil(max(max_R - min_R, max_C - min_C) / 2)
print(ans)