N = int(input())
T = []
V = []

for _ in range(N):
    Ti, Vi = map(int,input().split())
    T.append(Ti)
    V.append(Vi)

humidifier = V[0]

for i in range(N - 1):
    humidifier -= T[i + 1] - T[i]
    humidifier = max(0, humidifier)
    humidifier += V[i + 1]

print(humidifier)
    


