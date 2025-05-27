N = int(input())
beans = {}

for _ in range(N):
    A, C = map(int,input().split())
    if C not in beans:
        beans[C] = A
    else:
        beans[C] = min(beans[C], A)

print(max(beans.values()))