intermediate_dicrections = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]

D = input()

opposite_index = (intermediate_dicrections.index(D) + 4) % 8

print(intermediate_dicrections[opposite_index])
