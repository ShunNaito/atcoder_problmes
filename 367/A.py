A, B, C = map(int,input().split())

if B < C:
    if not B < A < C:
        print("Yes")
    else:
        print("No")
elif B > C:
    if C < A < B:
        print("Yes")
    else:
        print("No")
