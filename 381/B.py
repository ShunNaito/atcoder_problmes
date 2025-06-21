S = input()

if len(S) % 2 == 1:
    print("No")
    exit()

for i in range(0, len(S), 2):
    if S[i] != S[i+1]:
        print("No")
        exit()

if len(set(S)) != len(S) / 2:
    print("No")
    exit()

print("Yes")
    