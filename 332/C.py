N, M = map(int,input().split())
S = list(input())
logoT = 0
PlainT = M
ans = 0

for i in S:
    if i == '1':
        if PlainT >= 1:
            PlainT -= 1
        else:
            logoT += 1
    elif i == '2':
        logoT += 1
    elif i == '0':
        ans = max(ans, logoT)
        logoT = 0
        PlainT = M

print(max(ans, logoT))        
