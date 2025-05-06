N = int(input())
D = list(map(int,input().split()))
cnt = 0

for i in range(N):
    for j in range(1, D[i]+1):
        for i_num in list(str(i + 1)):
            for j_num in list(str(j)):
                if i_num != j_num:
                    break
            else:
                continue
            break
        else:
            cnt += 1

print(cnt)
