S = input()

A_pos = [index for index, value in enumerate(S) if value == "A"]
B_pos = [index for index, value in enumerate(S) if value == "B"]
C_pos = [index for index, value in enumerate(S) if value == "C"]
ans = 0

for i in A_pos:
    for j in B_pos:
        if j <= i:
            continue
        for k in C_pos:
            if k <= j:
                continue
            if j - i == k - j:
                ans += 1

print(ans)