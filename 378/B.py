import math
N = int(input())

qr = [tuple(map(int,input().split())) for _ in range(N)]

Q = int(input())

for _ in range(Q):
    t, d = map(int,input().split())
    print(qr[t-1][1] + qr[t-1][0] * math.ceil((d - qr[t-1][1]) / qr[t-1][0]))