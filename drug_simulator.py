import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# Time
t = np.linspace(0, 8, 200)

fig, ax = plt.subplots(figsize=(8, 5))
plt.subplots_adjust(bottom=0.25)

# Initial k1 = 0.5
k1_init = 0.5
c = 100 * np.exp(-k1_init * t)
line, = ax.plot(t, c, 'r-', linewidth=2)

ax.set_xlabel('Time (hours)')
ax.set_ylabel('Drug Concentration')
ax.set_title('Interactive Drug Simulator - Emad-Sara Model')
ax.grid(True)
ax.set_ylim(0, 105)

# Slider
ax_slider = plt.axes([0.2, 0.1, 0.6, 0.03])
slider = Slider(ax_slider, 'k1 value', 0.1, 2.0, valinit=k1_init)

def update(val):
    k1 = slider.val
    new_c = 100 * np.exp(-k1 * t)
    line.set_ydata(new_c)
    fig.canvas.draw_idle()

slider.on_changed(update)
plt.show()