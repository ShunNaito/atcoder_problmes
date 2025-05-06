N = int(input())
A = list(set(map(int,input().split())))

print(sorted(A, reverse=True)[1])
