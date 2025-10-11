a = list(map(int,input().split()))
x = 15

right = 0
total = 0
ans = 0
for left in range(len(a)):
    while right < len(a) and total + a[right] <= 15:
        total += a[right]
        right += 1

    ans += right - left

    if left == right:
        right += 1
    else:
        total -= a[left]

print(ans)

