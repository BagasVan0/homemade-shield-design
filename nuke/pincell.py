import os
import openmc
import matplotlib.pyplot as plt

openmc.config['cross_sections'] = os.path.expanduser('~/nuclear/data_pin/cross_sections.xml')

fuel = openmc.Material()
fuel.add_nuclide('U235', 0.032)
fuel.add_nuclide('U238', 0.968)
fuel.add_element('O', 2)
fuel.set_density('g/cm3', 10.4)

clad = openmc.Material()
clad.add_element('Zr', 1)
clad.set_density('g/cm3', 6.55)

def for_water(thermal):
    water = openmc.Material()
    water.add_element('H', 2)
    water.add_element('O', 1)
    water.set_density('g/cm3', 0.74)
    if thermal:
        water.add_s_alpha_beta('c_H_in_H2O')
    return water

def count_k(pitch, complete):
    water = for_water(complete)
    r1 = openmc.ZCylinder(r=0.39)
    r2 = openmc.ZCylinder(r=0.40)
    r3 = openmc.ZCylinder(r=0.46)
    box = openmc.model.RectangularPrism(pitch, pitch, boundary_type='reflective')
    cells = [
        openmc.Cell(fill=fuel, region=-r1),
        openmc.Cell(region=+r1 & -r2),
        openmc.Cell(fill=clad if complete else None, region=+r2 & -r3),
        openmc.Cell(fill=water, region=+r3 & -box),
    ]
    mats = [fuel, water] + ([clad] if complete else [])
    s = openmc.Settings()
    s.batches, s.inactive, s.particles = 60, 10, 2000
    s.source = openmc.IndependentSource(space=openmc.stats.Point((0, 0, 0)))
    model = openmc.Model(openmc.Geometry(cells), openmc.Materials(mats), s)
    with openmc.StatePoint(model.run(output=False)) as sp:
        return sp.keff

pitches = [1.0, 1.1, 1.26, 1.45, 1.7, 2.0, 2.3]
for complete, name, force in [(False, 'scratch', 'o--'), (True, 'complete', 'o-')]:
    result = []
    for p in pitches:
        k = count_k(p, complete)
        print(f"{name} pitch {p} cm: k = {k.n:.4f} ± {k.s:.4f}")
        result.append(k.n)
    plt.plot(pitches, result, force, label=name)

plt.xlabel('Pitch (cm)')
plt.ylabel('k-infinity')
plt.legend()
plt.savefig('results/pincell.png')