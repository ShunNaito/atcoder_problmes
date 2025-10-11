a = list(map(int,input().split()))
x = 15

ans = 0
for i in range(len(a)):
    total = 0
    counter = 0
    for j in range(i, len(a)):
        if total + a[j] <= x:
            total += a[j]
            counter += 1
        else:
            break
    ans += counter

print(ans)

