R, G, B = map(int,input().split())
C = input()

if C == "Blue":
    ans = min(R, G)
elif C == "Red":
    ans = min(G, B)
else:
    ans = min(R, B)

print(ans)