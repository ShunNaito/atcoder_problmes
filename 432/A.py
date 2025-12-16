ABC = list(map(int,input().split()))

ABC.sort(reverse=True)

print(*ABC, sep='')

