D, F = map(int,input().split())

n = (D - F) // 7 + 1

ans = (F + 7 * n) % D

print(ans)