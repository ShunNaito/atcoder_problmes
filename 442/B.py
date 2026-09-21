Q = int(input())

volume = 0
playing = False

for _ in range(Q):
    A = int(input())
    if A == 1:
        volume += 1
    elif A == 2:
        if volume != 0:
            volume -= 1
    elif A == 3:
        if playing:
            playing = False
        else:
            playing = True
    
    if playing and volume >= 3:
        print("Yes")
    else:
        print("No")
