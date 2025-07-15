N = int(input())
S = ""
c = []
l = []

for _ in range(N):
    c_i, l_i = input().split()
    c.append(c_i)
    l.append(int(l_i))

if sum(l) > 100:
    print("Too Long")
else:
    for char, num in zip(c, l):
        S += char * num
    print(S)
    