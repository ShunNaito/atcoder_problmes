N, K = map(int,input().split())
A = list(map(int,input().split()))
num = 1

for i in A:
    num = num * i
    if len(str(num)) >= K + 1:
        num = 1

print(num)
