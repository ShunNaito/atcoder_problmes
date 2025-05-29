A = list(map(int,input().split()))
total = 0

for c in range(1, 5):
    count = 0
    for i in A:
        if i == c:
            count += 1
    total += count // 2

print(total)