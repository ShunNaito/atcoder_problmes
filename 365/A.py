Y = int(input())

# if Y % 4 != 0:
#     print(365)
# elif Y % 400 == 0 or (Y % 4 == 0 and Y % 100 == 0):
#     print(366)
if Y % 400 == 0 or (Y % 4 == 0 and Y % 100 != 0):
    print(366)
else:
    print(365)