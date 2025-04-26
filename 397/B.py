S = list(input())
cnt = 0
i = 0

while i < len(S):
    # 奇数文字目がi → 添字が偶数のものがi
    if i % 2 == 0 and S[i] == "o":
        S.insert(i, "i")
        cnt += 1
    # 偶数文字目がo → 添字が奇数のものがo
    if i % 2 == 1 and S[i] == "i":
        S.insert(i, "o")
        cnt += 1
    i += 1
else:
    if len(S) % 2 == 1:
        if S[-1] == "i":
            S.append("o")
        else:
            S.append("i")
        cnt += 1

# print(S)
print(cnt)
