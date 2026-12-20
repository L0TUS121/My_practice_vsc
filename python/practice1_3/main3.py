import math

n = float(input("n = "))
V = math.pow(2, 32-n) - 2

print(round(V))