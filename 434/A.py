import math

W, B = map(int,input().split())

print(math.ceil((W * 1000 + 1) / B))
