A, B = map(int,input().split())

for i in range(10):
    if i == A + B:
        continue
    print(i)
    break