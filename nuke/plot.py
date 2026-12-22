import matplotlib.pyplot as plt

t = [36, 37, 38, 39]
d = [14.61, 12.45, 10.70, 9.18]
e = [0.16, 0.14, 0.12, 0.10]

plt.errorbar(t, d, yerr=[2*x for x in e], marker='o', capsize=4)
plt.axhline(10, color='red', linestyle='--', label='Limit 10 uSv/h')
plt.xlabel('Total thickness (cm), incl. 2 cm Pb')
plt.ylabel('Dose rate (uSv/h)')
plt.title('Water + lead shield, 1e7 n/s')
plt.legend()
plt.grid(alpha=0.3)
plt.savefig('results/shields.png', dpi=200)
plt.show()