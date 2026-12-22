import openmc
import matplotlib.pyplot as plt

liquid = openmc.Material()
liquid.add_element('H', 2)
liquid.add_element('O', 1)
liquid.set_density('g/cm3', 1.0)

iron = openmc.Material()
iron.add_element('Fe', 1)
iron.set_density('g/cm3', 7.87)

def passed(mats, thick):
    outer = openmc.Sphere(r=thick, boundary_type='vacuum')
    model = openmc.Model()
    model.materials = openmc.Materials([mats])
    model.geometry = openmc.Geometry([openmc.Cell(fill=mats, region=-outer)])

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

thick = [5, 10, 20, 30, 40]
for name, mats in [('Liquid', liquid), ('Iron', iron)]:
    result = []
    for t in thick:
        f = passed(mats, t)
        result.append(f)
        print(f"{name} {t} cm: {f:.3%} passed")
    plt.semilogy(thick, result, 'o-', label=name)

plt.xlabel('Shield thickness (cm)')
plt.ylabel('Passed neutron fraction')
plt.legend()
plt.savefig('shields.png')