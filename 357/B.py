S = input()

uppercase = 0
lowercase = 0

for i in range(len(S)):
    if ord("a") <= ord(S[i]) <= ord("z"):
        lowercase += 1
    else:
        uppercase += 1

if uppercase > lowercase:
    ans = S.upper()
else:
    ans = S.lower()

print(ans)
