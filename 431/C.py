N, M, K = map(int,input().split())
H = list(map(int,input().split()))
B = list(map(int,input().split()))

H.sort()
B.sort()
# print(H)
# print(B)
j = 0
count = 0

for i in range(N):
    while j < M:
        if H[i] <= B[j]:
            # print(H[i], B[j])
            ok = True
            count += 1
        else:
            ok = False
        j += 1
        if ok:
            break

if count >= K:
    print("Yes")
else:
    print("No")