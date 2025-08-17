words = {"red": "SSS", "blue": "FFF", "green": "MMM"}

S = input()

if S in words:
    ans = words[S]
else:
    ans = "Unknown"

print(ans)