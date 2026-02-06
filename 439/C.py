import collections
N = int(input())

x = 1
y = x + 1

ans = []

while x ** 2 + y ** 2 <= N:
    while x ** 2 + y ** 2 <= N:
        ans.append(x ** 2 + y ** 2)
        y += 1
    x += 1
    y = x + 1

c = collections.Counter(ans)
# print(c.most_common()[-1])
res = [i for i in ans if c[i] == 1]
res.sort()
print(len(res))
print(*res)