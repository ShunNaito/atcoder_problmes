a, b, c, d, e, f = map(int,input().split())
g, h, i, j, k, l = map(int,input().split())
width = -1
height = -1
depth = -1

for m in range(a, d + 1):
    if g <= m <= j:
        width += 1

for n in range(b, e + 1):
    if h <= n <= k:
        height += 1

for o in range(c, f + 1):
    if i <= o <= l:
        depth += 1

volume = width * height * depth
# print(volume, width, height, depth)

if volume > 0:
    print("Yes")
else:
    print("No")