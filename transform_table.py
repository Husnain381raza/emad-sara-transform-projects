import matplotlib.pyplot as plt

# Data for table
data = [
    ["1", "1", "1 / s"],
    ["t", "t", "1 / s^2"],
    ["t^2", "t^2", "2 / s^3"],
    ["e^(a*t)", "e^(a*t)", "1 / (s - a)"],
    ["sin(a*t)", "sin(a*t)", "a / (s^2 + a^2)"],
    ["cos(a*t)", "cos(a*t)", "s / (s^2 + a^2)"],
]

columns = ["No.", "Function f(t)", "Emad-Sara Transform"]

fig, ax = plt.subplots(figsize=(8, 3.5))
ax.axis('off')
ax.axis('tight')

table = ax.table(cellText=data, colLabels=columns, loc='center', cellLoc='center')
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1, 1.8)

plt.title('Emad-Sara Transform Table', fontsize=14, fontweight='bold', pad=20)
plt.show()