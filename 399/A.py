N = int(input())
S = input()
T = input()
C = 0

for i in range(N):
    if S[i] != T[i]:
        C += 1

print(C)
