# S = list(input().split())
S = input().split()
print(type(S))

if S[0] == "sick" and S[1] == "sick":
    ans = 1
if S[0] == "fine" and S[1] == "sick":
    ans = 3
if S[0] == "sick" and S[1] == "fine":
    ans = 2
if S[0] == "fine" and S[1] == "fine":
    ans = 4

print(ans)
