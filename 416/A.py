N, L, R = map(int,input().split())
S = input()
# print([i == "o" for i in S[L-1:R]])
if all([i == "o" for i in S[L-1:R]]):
    print("Yes")
else:
    print("No")