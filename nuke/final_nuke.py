import openmc, os
import numpy as np

openmc.config['cross_sections'] = os.path.expanduser('~/nuclear/data_gamma/cross_sections.xml')

def mats(elements, rho):
    m = openmc.Material()
    for name, n in elements:
        m.add_element(name, n)
    m.set_density('g/cm3', rho)
    return m

def dose(R, pb=2, split=False):
    openmc.reset_auto_ids()
    water = mats([('H', 2), ('O', 1)], 1.0)
    lead = mats([('Pb', 1)], 11.35)

    inner = openmc.Sphere(r=R - pb)
    outer = openmc.Sphere(r=R)
    edge = openmc.Sphere(r=R + 1, boundary_type='vacuum')
    detector = openmc.Cell(region=+outer & -edge)

    model = openmc.Model()
    model.materials = openmc.Materials([water, lead])
    model.geometry = openmc.Geometry([
        openmc.Cell(fill=water, region=-inner),
        openmc.Cell(fill=lead, region=+inner & -outer),
        detector])
    model.settings.run_mode = 'fixed source'
    model.settings.batches = 20
    model.settings.particles = 50000
    model.settings.photon_transport = True
    model.settings.source = openmc.IndependentSource(space=openmc.stats.Point(), energy=openmc.stats.Watt())

    for p in ['neutron', 'photon']:
        energy, coef = openmc.data.dose_coefficients(p, geometry='AP')
        t = openmc.Tally(name=p)
        t.filters = [openmc.CellFilter(detector), openmc.ParticleFilter([p]), openmc.EnergyFunctionFilter(energy, coef)]
        t.scores = ['flux']
        model.tallies.append(t)

    k = 1e7 * 3600 / 1e6 / (4/3 * np.pi * ((R+1)**3 - R**3))
    with openmc.StatePoint(model.run(output=False)) as sp:
        tallies = [sp.get_tally(name=p) for p in ['neutron', 'photon']]
        if split:
            return [(t.mean.sum()*k, t.std_dev.sum()*k) for t in tallies]
        total = sum(t.mean.sum() for t in tallies) * k
        err = np.hypot(*[t.std_dev.sum() for t in tallies]) * k
    return total, err

if __name__ == "__main__":    
    for R, mult in [(44, 2), (49, 4)]:
        total, err = dose(R)
        total, err = total * mult, err * mult
        status = "SAFE" if total + 2*err < 10 else "OVER/MARGINAL"
        print(f"source {mult}x, total {R} cm: {total:.2f} +/- {err:.2f} {status}", flush=True)