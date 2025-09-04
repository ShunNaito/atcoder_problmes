N = int(input())
counter = 0

for i in range(N):
    A, B = map(int,input().split())
    if B > A:
        counter += 1
        
print(counter)
