# Emad-Sara Transform Calculator
# Thesis Chapter 2 se

beta = 2

# ES{1} = 1 / beta^3
result1 = 1 / (beta**3)
print("ES{1} =", result1)

# ES{mu} = 1 / beta^4
result2 = 1 / (beta**4)
print("ES{mu} =", result2)

# Thesis Chapter 3, Model 1: c1 = c0 * e^(-k1 * mu)
import math
c0 = 100
k1 = 0.5
mu = 2
c1 = c0 * math.exp(-k1 * mu)
print("c1(mu) =", c1)