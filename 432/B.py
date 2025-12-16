X = list(input())

X.sort()
not_zero = []
zero = []

for i in range(len(X)):
    if X[i] == "0":
        zero.append(X[i])
    else:
        not_zero.append(X[i])

ans = ""

for i in range(len(X)):
    if i == 0:
        ans += not_zero.pop(0)
        continue
    if zero:
        ans += zero.pop()
    else:
        ans += not_zero.pop(0)

print(ans)