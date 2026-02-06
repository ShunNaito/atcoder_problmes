from collections import defaultdict
N = int(input())

x = 1
y = x + 1

count = defaultdict(int)

while x ** 2 + y ** 2 <= N:
    while x ** 2 + y ** 2 <= N:
        count[x ** 2 + y ** 2] += 1
        y += 1
    x += 1
    y = x + 1

ans = []

for key, value in count.items():
    if value == 1:
        ans.append(key)

ans.sort()
print(len(ans))
print(*ans)