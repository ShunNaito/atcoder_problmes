N = int(input())
T = []
V = []

for _ in range(N):
    Ti, Vi = map(int,input().split())
    T.append(Ti)
    V.append(Vi)

j = 0

humidifier = 0

for i in range(1, T[-1] + 1):
    if humidifier:
        humidifier -= 1
    if T[j] == i:
        humidifier += V[j]
        j += 1

print(humidifier)
