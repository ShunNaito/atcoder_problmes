W, B = map(int,input().split())

S = "wbwbwwbwbwbw" * 15

N = W + B

for i in range(len(S)):
    W_count = 0
    B_count = 0
    for char in S[i:i + N]:
        if char == "w":
            W_count += 1
        else:
            B_count += 1
    if W_count == W and B_count == B:
        print("Yes")
        break
else:
    print("No")
