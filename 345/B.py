# import math
from decimal import Decimal, ROUND_CEILING
X = input()

tmp = X[:-1] + "." + X[-1]

ans = Decimal(tmp).quantize(Decimal('0'), ROUND_CEILING)
# intがないと-0になってしまう
print(int(ans))
# print(math.ceil(float(ans)))
