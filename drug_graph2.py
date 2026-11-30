import numpy as np
import matplotlib.pyplot as plt

# Time from 0 to 8 hours
t = np.linspace(0, 8, 100)

# Drug A: Fast decay, k1 = 1.0
cA = 100 * np.exp(-1.0 * t)

# Drug B: Slow decay, k1 = 0.3
cB = 100 * np.exp(-0.3 * t)

# Plot both
plt.figure(figsize=(8, 5))
plt.plot(t, cA, 'r-', linewidth=2, label='Drug A (Fast, k1=1.0)')
plt.plot(t, cB, 'b--', linewidth=2, label='Drug B (Slow, k1=0.3)')

plt.xlabel('Time (hours)')
plt.ylabel('Drug Concentration')
plt.title('Comparison of Two Drugs - Emad-Sara Transform Model')
plt.legend()
plt.grid(True)
plt.show()