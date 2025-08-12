N = int(input())
S = input()
ans = ""

for i in range(len(S) - 1, -1, -1):
    ans += S[i]
    if len(ans) == 3:
        break

if ans == "aet":
    print("Yes")
else:
    print("No")
