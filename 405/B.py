N, M = map(int,input().split())
A = list(map(int,input().split()))
operation_count = 0

for _ in range(N):
    for i in range(1, M + 1):
        if i not in A:
            break
    else:
        A.pop()
        operation_count += 1
        continue
    break

print(operation_count)