# 🛡️ shield-lab

A side quest that got kinda serious: building a **water + lead** radiation shield in OpenMC, on an 8 GB M2 MacBook that got pretty toasty.

## The winner
**37 cm of water + 2 cm of lead** is enough to stay under 10 µSv/h. Let's go.

| Source (neutrons/s) | Total thickness | Dose (µSv/h) |
|---|---|---|
| 1e7 | 39 cm | 9.18 |
| 2e7 | 44 cm | 8.97 |
| 4e7 | 49 cm | 9.51 |

![plot](results/shield.png)

## What I figured out
- Water is great at stopping neutrons, lead is great at stopping gamma.
- Too much lead actually backfires if the total thickness stays the same.
- Double the source doesn't mean double the thickness, bro. Just add about 5 cm.
- Guessing isn't enough. I thought a design was safe, then the sim said nope.

## What's inside
- `shield.py`: water vs iron showdown
- `multi_layer.py`: trying out layer arrangements
- `layer_material.py`: iron vs lead
- `min_thickness.py`: finding the thinnest shield that's still safe
- `plot_dose.py`: makes the plot
- `scratch/`: early fumbling around, don't trust it

## How to run
```bash
source venv/bin/activate
python3 scripts/min_thickness.py
```
You'll need OpenMC + ENDF/B-VII.1 data. The data path is set inside each script.

## Disclaimer
This is a learning project. It's an ideal sphere with a point source, so **don't build a real shield from this**.