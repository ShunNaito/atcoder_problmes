points = []

def calculate_distance(A, B):
    return (B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2

for _ in range(3):
    x, y = map(int,input().split())
    points.append((x, y))

ABC = []
ABC.append(calculate_distance(points[0], points[1]))
ABC.append(calculate_distance(points[1], points[2]))
ABC.append(calculate_distance(points[0], points[2]))

ABC.sort()

if ABC[2] == (ABC[0] + ABC[1]):
    print("Yes")
else:
    print("No")

