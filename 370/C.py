S = list(input())
T = list(input())

X = []
N = len(S)

while S != T:
    Xi = []
    for i in range(N):
        if S[i] != T[i]:
            # print(S)
            changed_S = S.copy()
            changed_S[i] = T[i]
            Xi.append(changed_S)
            # Xi.append("".join(changed_S))
    Xi.sort()
    # print(Xi)
    
    X.append("".join(Xi[0]))
    S = Xi[0]

M = len(X)
print(M)

for i in range(M):
    print(X[i])

