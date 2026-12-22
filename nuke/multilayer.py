import openmc
import matplotlib.pyplot as plt

water = openmc.Material()
water.add_element('H', 2)
water.add_element('O', 1)
water.set_density('g/cm3', 1.0)

iron = openmc.Material()
iron.add_element('Fe', 1)
iron.set_density('g/cm3', 7.87)

def passed(inside, outer_mats, lim):
    outer = openmc.Sphere(r=40, boundary_type='vacuum')
    if lim <= 0 or lim >= 40:
        mats = outer_mats if lim <= 0 else inside
        cells = [openmc.Cell(fill=mats, region=-outer)]
    else:
        mid = openmc.Sphere(r=lim)
        cells = [openmc.Cell(fill=inside, region=-mid), openmc.Cell(fill=outer_mats, region=+mid & -outer)]

    model = openmc.Model()
    model.materials = openmc.Materials([water, iron])
    model.geometry = openmc.Geometry(cells)
    model.settings.run_mode = 'fixed source'
    model.settings.batches = 10
    model.settings.particles = 10000
    model.settings.source = openmc.IndependentSource(space=openmc.stats.Point(), energy=openmc.stats.Watt())

    tally = openmc.Tally(name='leaked')
    tally.filters = [openmc.SurfaceFilter(outer)]
    tally.scores = ['current']
    model.tallies = openmc.Tallies([tally])

    with openmc.StatePoint(model.run(output=False)) as sp:
        return abs(sp.get_tally(name='leaked').mean.sum())

portion = [0, 10, 20, 30, 40]
for label, iron_inside in [('Iron insides', True), ('Iron outsides', False)]:
    result = []
    for t in portion:
        if iron_inside:
            f = passed(iron, water, t)
        else:
            f = passed(water, iron, 40 - t)
        result.append(f)
        print(f"{label}, iron {t} cm: {f:.3%} passed")
    plt.semilogy(portion, result, 'o-', label=label)

plt.xlabel('Iron thickness (cm), total 40 cm')
plt.ylabel('Passed neutron fraction')
plt.legend()
plt.savefig('multilayered.png')