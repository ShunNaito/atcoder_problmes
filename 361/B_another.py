a, b, c, d, e, f = map(int,input().split())
g, h, i, j, k, l = map(int,input().split())
width = 0
height = 0
depth = 0

def calc_overlapped_length(m, n, o, p):
    length = 0
    if m >= o and p > m:
        if p <= n:
            length = p - m
        else:
            length = n - m
    elif m <= o and o < n:
        if p <= n:
            length = p - o
        else:
            length = n - o
    return length

width = calc_overlapped_length(a, d, g, j)
height = calc_overlapped_length(b, e, h, k)
depth = calc_overlapped_length(c, f, i, l)

volume = width * height * depth
# print(volume, width, height, depth)

if volume:
    print("Yes")
else:
    print("No")