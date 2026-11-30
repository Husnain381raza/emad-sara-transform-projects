import math
import matplotlib.pyplot as plt

# Thesis Chapter 3, Model 1
c0 = 100
k1 = 0.5

time = [0, 1, 2, 3, 4, 5, 6, 7, 8]
drug = []

for mu in time:
    c1 = c0 * math.exp(-k1 * mu)
    drug.append(c1)
    print(mu, c1)

plt.plot(time, drug)
plt.xlabel("Time (mu)")
plt.ylabel("Drug c1(mu)")
plt.title("Drug decreasing with time - Thesis Model 1")
plt.grid(True)
plt.show()