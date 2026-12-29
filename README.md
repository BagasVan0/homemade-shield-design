# homemade shield design (by me)

so, what i made right here is a **water + lead** radiation shield design in OpenMC, on an 8 GB M2 MacBook that got pretty toasty. Then i went on to poke at reactor physics with a PWR pin cell.

This is kind of a turning point where it isn't just about coding anymore. So, i'll likely start studying nuclear engineering to pursue it as a career.

## Shield: final result
**37 cm of water + 2 cm of lead** is enough to stay under 10 µSv/h at 1e7 neutrons/s.

| Source (neutrons/s) | Total thickness | Dose (µSv/h) |
|---|---|---|
| 1e7 | 39 cm | 9.18 |
| 2e7 | 44 cm | 8.97 |
| 4e7 | 49 cm | 9.51 |
| 8e7 | 56 cm | 8.83 |

![plot](results/shields.png)

![neutron vs gamma](results/neutron_gamma.png)

### What I figured out
- Water is great at stopping neutrons, lead is great at stopping gamma.
- Too much lead actually backfires if the total thickness stays the same.
- Double the source doesn't mean double the thickness blud. Just add about 5-7 cm.
- Neutrons dominate in thin shields, but gammas take over at around 50 cm.
- Guessing isn't enough. I thought the design was safe, then the simulation said nope.

## Pin cell: how much water does a fuel rod want?
One PWR fuel rod (UO2, 3.2% enriched) repeated forever, varying the pitch (rod spacing).

| Model | k-inf at 1.26 cm | k-inf at 1.45 cm (highest tested) |
|---|---|---|
| scratch (no cladding, no thermal scattering) | ~1.41 | ~1.44 |
| complete (Zr cladding + thermal scattering) | 1.386 | 1.426 |

![pin cell](results/pincell.png)

- There's a peak. Left of it = not enough water, right of it = water starts eating too many neutrons.
- A typical PWR pitch (1.26 cm) sits left of the peak, so hotter (thinner) water lowers k. A built-in brake.
- The scratch model is overconfident. means its k comes out higher than the complete one.

## What's inside (`nuke/`)
- `shield.py`: water vs iron
- `multilayer.py`: trying out layer arrangements
- `final1.py`: iron vs lead
- `final_nuke.py`: the shield model and safety check
- `optimizer.py`: finding the thinnest shield that's still safe
- `plot.py`, `plot_split.py`: making the plots
- `pincell.py`: the pin cell pitch 
- `scratch/`: early fumbling around, don't trust it

## How to run
From the project folder:
```bash
sh run.sh 8 10              # shield optimizer: source multiplier, dose limit in µSv/h
sh run.sh nuke/pincell.py   # pin cell study
```
You'll need OpenMC (in `venv/`) + ENDF/B-VII.1 data. The data path is set inside the scripts.

The pin cell expects its data in `~/nuclear/data_pin`:
```bash
venv/bin/python -m pip install openmc_data_downloader
venv/bin/python venv/bin/openmc_data_downloader -l ENDFB-7.1-NNDC -e U O H Zr -s c_H_in_H2O -d ~/nuclear/data_pin
```

## Disclaimer & Notes
This is a learning project. The shield is an ideal sphere with a point source, and primary gammas from the source aren't modeled, so **don't build a real shield from this**. The pin cell is an infinite lattice with fresh fuel, not a real reactor.