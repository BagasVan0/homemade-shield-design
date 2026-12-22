import openmc, os
import numpy as np

openmc.config['cross_sections'] = os.path.expanduser('~/nuclear/data_gamma/cross_sections.xml')

def mats(element, rho):
    m = openmc.Material()
    for name, total in element:
        m.add_element(name, total)
    m.set_density('g/cm3', rho)
    return m

water = mats([('H', 2), ('O', 1)], 1.0)
iron = mats([('Fe', 1)], 7.87)
lead = mats([('Pb', 1)], 11.35)

def dose(layer, thick):
    lim = openmc.Sphere(r=40 - thick) if thick else None
    r40 = openmc.Sphere(r=40)
    edge = openmc.Sphere(r=41, boundary_type='vacuum')
    if thick:
        cells = [openmc.Cell(fill=water, region=-lim),
                 openmc.Cell(fill=layer, region=+lim & -r40)]
    else:
        cells = [openmc.Cell(fill=water, region=-r40)]
    detector = openmc.Cell(region=+r40 & -edge)

    model = openmc.Model()
    model.materials = openmc.Materials([water, layer])
    model.geometry = openmc.Geometry(cells + [detector])
    model.settings.run_mode = 'fixed source'
    model.settings.batches = 20
    model.settings.particles = 100000
    model.settings.photon_transport = True
    model.settings.source = openmc.IndependentSource(
        space=openmc.stats.Point(), energy=openmc.stats.Watt())

    for types in ['neutron', 'photon']:
        energy, coef = openmc.data.dose_coefficients(types, geometry='AP')
        t = openmc.Tally(name=types)
        t.filters = [openmc.CellFilter(detector),
                     openmc.ParticleFilter([types]),
                     openmc.EnergyFunctionFilter(energy, coef)]
        t.scores = ['flux']
        model.tallies.append(t)

    volume = 4/3 * np.pi * (41**3 - 40**3)
    with openmc.StatePoint(model.run(output=False)) as sp:
        result = []
        for j in ['neutron', 'photon']:
            t = sp.get_tally(name=j)
            k = 1e7 * 3600 / 1e6 / volume
            result += [t.mean.sum() * k, t.std_dev.sum() * k]
        return result

cases = [('Water', iron, 0)] + [(name, layer, thick) for name, layer in [('Iron', iron), ('Lead', lead)] for thick in [2, 5, 10]]

for name, layer, thick in cases:
    n, sn, g, sg = dose(layer, thick)
    total, err = n + g, np.hypot(sn, sg)
    print(f"{name} {thick} cm: {total:.2f} +/- {err:.2f} uSv/hour " f"(n {n:.2f}, g {g:.2f})", flush=True)