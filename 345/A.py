S = input()

if S[0] != "<":
    print("No")
    exit()

if S[-1] != ">":
    print("No")
    exit()

for i in range(1, len(S) - 1):
    if S[i] == "=":
        ans = "Yes"
    else:
        print("No")
        exit()

print(ans)