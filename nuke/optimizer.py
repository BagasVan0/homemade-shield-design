import sys
from final_nuke import dose

mult = float(sys.argv[1]) if len(sys.argv) > 1 else 1
limit = float(sys.argv[2]) if len(sys.argv) > 2 else 10

def safe(R):
    total, err = dose(R)
    total, err = total * mult, err * mult
    ok = total + 2*err < limit
    print(f" {R} cm: {total:.2f} +/- {err:.2f} {'safe' if ok else 'not yet'}", flush=True)
    return ok

down, up = 20, 70
if safe(down) or not safe(up):
    sys.exit("The result falls outside the 20-70 cm range.")

while up - down > 1:
    mid = (down + up) // 2
    if safe(mid):
        up = mid
    else:
        down = mid

print(f"Source {mult}x, limit {limit} µSv/hour: minimum {up} cm (lead 2 cm + water {up - 2} cm)")