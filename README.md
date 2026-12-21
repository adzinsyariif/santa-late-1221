# Santa's Late Delivery Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/adzinsyariif/santa-late-1221/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/adzinsyariif/santa-late-1221/reward.svg)

A tiny Python program that writes Santa's one-line excuse for a late
Christmas delivery to `/output/entry.txt`. The joke turns on a status
change mid-route: the recipient was on the Nice list when Santa left the
Pole, committed one small, specific, universally judged parking-lot sin,
and Santa had to turn the sleigh around for coal — which is both why he
is late and why the parcel at the door is not the one anyone expected.

## Run

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`, creating the directory if
needed. For a local test, pass an output path as the first argument or
set `OUTPUT_PATH`:

```sh
python3 main.py /tmp/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

No dependencies beyond the Python 3 standard library.
