N, M = map(int,input().split())
S = input()
T = input()

def calc_distance(target, current):
    count = 0
    while current != target:
        current += 1
        if current >= 10:
            current = 0
        count += 1
    return count

ans = M * 10

for i in range(N - M + 1):
    operate_count = 0
    for j in range(M):
        operate_count += calc_distance(int(S[i + j]), int(T[j]))
    ans = min(ans, operate_count)

print(ans)

