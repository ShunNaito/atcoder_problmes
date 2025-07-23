S = input()
# counter = 0
ans = []

for i, v in enumerate(S):
    i += 1
    if v == "#":
        # counter += 1
        ans.append(i)
    if len(ans) == 2:
        print(str(ans[0]) + "," + str(ans[1]))
        ans = []