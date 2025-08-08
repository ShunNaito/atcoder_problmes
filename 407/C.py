S = list(map(int, input()))

A = 0
B = 0

while len(S) > 0:
    end = S.pop()
    # B += end
    B += (end - B) % 10
    # for i in range(len(S)):
    #     if S[i] - end < 0:
    #         S[i] = 10 + (S[i] - end)
    #     else:
    #         S[i] = S[i] - end
    A += 1
    # print(S)

print(A + B)
    
    
    