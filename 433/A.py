X, Y, Z = map(int,input().split())

years = (X - Y * Z) / (Z - 1)

if years >= 0 and years.is_integer():
    print("Yes")
else:
    print("No")
