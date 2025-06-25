pentagon = ["A", "B", "C", "D", "E"]

S = input()
T = input()

def calc_length(point1, point2):
    segment_length = abs(pentagon.index(point1) - pentagon.index(point2))
    if segment_length == 2 or segment_length == 3:
        return False
    else:
        return True
        

S_length_is_one = calc_length(S[0], S[1])
T_length_is_one = calc_length(T[0], T[1])

if S_length_is_one == T_length_is_one:
    print("Yes")
else:
    print("No")

