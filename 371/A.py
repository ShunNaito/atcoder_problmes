# Sab Sac Sbc
# < < <
# A < B, A < C, B < C
# A < B < C
# < < >
# A < B, A < C, B > C
# A < C < B

Sab, Sac, Sbc = input().split()
brothers = [""] * 3

a = 0
b = 0
c = 0

if Sab == ">":
    a += 1
else:
    b += 1

if Sac == ">":
    a += 1
else:
    c += 1

if Sbc == ">":
    b += 1
else:
    c += 1

brothers[a] = "A"
brothers[b] = "B"
brothers[c] = "C"

print(brothers[1])



    
