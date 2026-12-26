from pathlib import Path
import matplotlib.pyplot as plt
from final_nuke import dose

thick = [39, 45, 51, 57, 63, 70]
data = []
for R in thick:
    n, g = dose(R, split=True)
    data.append((n, g))
    print(f"{R} cm: neutron {n[0]:.3f}, gamma {g[0]:.3f}", flush=True)

for i, label in enumerate(['neutron', 'gamma']):
    plt.errorbar(thick, [d[i][0] for d in data], yerr=[2*d[i][1] for d in data], marker='o', capsize=3, label=label)

plt.yscale('log')
plt.xlabel('Total thickness (cm)')
plt.ylabel('Dose rate (µSv/h), source 1x')
plt.legend()
plt.grid(True, which='both', alpha=0.3)

out = Path(__file__).resolve().parent.parent / 'results'
out.mkdir(exist_ok=True)
plt.savefig(out / 'neutron_gamma.png', dpi=150)
print("Saved:", out / 'neutron_gamma.png')