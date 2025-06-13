N = int(input())
can_eat = True
previous_S = ""

for i in range(N):
    if not can_eat:
        print("No")
        break
    S = input()
    if previous_S == "sweet" and S == "sweet":
        can_eat = False
    previous_S = S
else:
    print("Yes")

        