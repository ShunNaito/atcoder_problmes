N = int(input())
H = list(map(int,input().split()))

T = 0
attack = [1, 1, 3]

for i in range(N):
    T += 3 * (H[i] // 5)
    reminder = H[i] % 5
    while reminder > 0:
        T += 1
        if T % 3 == 0:
            reminder -= 3
        else:
            reminder -= 1

print(T)
