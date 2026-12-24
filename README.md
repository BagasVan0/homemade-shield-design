# homemade shield design (by me)

so, what i make right here is a design of radiation shield by building a **water + lead** radiation shield in OpenMC, on an 8 GB M2 MacBook that got pretty toasty.
This is a kind of turning point when coding isn't a thing anymore. So, i'll likely start studying about nuclear engineering to pursuit my career.

## Result (Final exceed)
**37 cm of water + 2 cm of lead** is enough to stay under 10 µSv/h.

| Source (neutrons/s) | Total thickness | Dose (µSv/h) |
|---|---|---|
| 1e7 | 39 cm | 9.18 |
| 2e7 | 44 cm | 8.97 |
| 4e7 | 49 cm | 9.51 |

![plot](results/shields.png)

## What I figured out
- Water is great at stopping neutrons, lead is great at stopping gamma.
- Too much lead actually backfires if the total thickness stays the same.
- Double the source doesn't mean double the thickness blud. Just add about 5 cm.
- Guessing isn't enough. I thought the design was safe, then the simulation said nope.

## What's inside
- `shields.py`: water vs iron 
- `multilayer.py`: trying out layer arrangements
- `final1.py`: iron vs lead
- `final_nuke.py`: finding the thinnest shield that's still safe
- `plot.py`: making the plot
- `scratch/`: early fumbling around, don't trust on it

## How to run
```bash
source venv/bin/activate
python3 nuke/final_nuke.py
```
You'll need OpenMC + ENDF/B-VII.1 data. The data path is set inside each script.

## Disclaimer
This is a learning project. It's an ideal sphere with a point source, so **don't build a real shield from this**.