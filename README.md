# homemade shield design (by me)

<<<<<<< HEAD
so, what i make right here is a design of radiation shield by building a **water + lead** radiation shield in OpenMC, on an 8 GB M2 MacBook that got pretty toasty.
This is a kind of turning point when coding isn't a thing anymore. So, i'll likely start studying about nuclear engineering to pursuit my career.

## Result (Final exceed)
**37 cm of water + 2 cm of lead** is enough to stay under 10 µSv/h.
=======
so, what i made right here is a **water + lead** radiation shield design in OpenMC, on an 8 GB M2 MacBook that got pretty toasty.

This is kind of a turning point where it isn't just about coding anymore. So, i'll likely start studying nuclear engineering to pursue it as a career.

## Result (Final exceed)
**37 cm of water + 2 cm of lead** is enough to stay under 10 µSv/h at 1e7 neutrons/s.
>>>>>>> afbec89 (updatinggggg)

| Source (neutrons/s) | Total thickness | Dose (µSv/h) |
|---|---|---|
| 1e7 | 39 cm | 9.18 |
| 2e7 | 44 cm | 8.97 |
| 4e7 | 49 cm | 9.51 |
| 8e7 | 56 cm | 8.83 |

![plot](results/shields.png)

![neutron vs gamma](results/neutron_gamma.png)

## What I figured out
- Water is great at stopping neutrons, lead is great at stopping gamma.
- Too much lead actually backfires if the total thickness stays the same.
<<<<<<< HEAD
- Double the source doesn't mean double the thickness blud. Just add about 5 cm.
- Guessing isn't enough. I thought the design was safe, then the simulation said nope.

## What's inside
- `shields.py`: water vs iron 
- `multilayer.py`: trying out layer arrangements
- `final1.py`: iron vs lead
- `final_nuke.py`: finding the thinnest shield that's still safe
- `plot.py`: making the plot
- `scratch/`: early fumbling around, don't trust on it
=======
- Double the source doesn't mean double the thickness blud. Just add about 5-7 cm.
- Neutrons dominate in thin shields, but gammas take over at around 50 cm.
- Guessing isn't enough. I thought the design was safe, then the simulation said nope.

## What's inside (`nuke/`)
- `shield.py`: water vs iron
- `multilayer.py`: trying out layer arrangements
- `final1.py`: iron vs lead
- `final_nuke.py`: the shield model and safety check
- `optimizer.py`: finding the thinnest shield that's still safe
- `plot.py`, `plot_split.py`: making the plots
- `scratch/`: early fumbling around, don't trust it
>>>>>>> afbec89 (updatinggggg)

## How to run
From the project folder:
```bash
./run.sh 8 10   # source multiplier, dose limit in µSv/h
```
You'll need OpenMC (in `venv/`) + ENDF/B-VII.1 data. The data path is set inside the scripts.

## Disclaimer
This is a learning project. It's an ideal sphere with a point source, and primary gammas from the source aren't modeled, so **don't build a real shield from this**.