N = int(input())

factors = []

for i in range(1, 10):
    if N % i == 0:
        factors.append(i)

ans = ""

for i in range(N + 1):
    for j in range(len(factors)):
        if i % (N / factors[j]) == 0:
            ans += str(factors[j])
            break
    else:
        ans += "-"

print(ans)

