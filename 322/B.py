N, M = map(int,input().split())
S = input()
T = input()
prefix = False
suffix = False

for s, t in zip(S, T):
    if s != t:
        break
else:
    prefix = True

for s, t in zip(S[::-1], T[::-1]):
    if s != t:
        break
else:
    suffix = True

if prefix and suffix:
    print("0")
elif prefix:
    print("1")
elif suffix:
    print("2")
else:
    print("3")
