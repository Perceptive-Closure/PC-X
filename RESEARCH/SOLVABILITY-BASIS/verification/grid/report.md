# Native enumeration of the two V2 grids

Run `python run.py > raw.json` from `verification/grid` with Python 3.13. The script uses only the standard library. The saved output came from 64-bit Windows Python 3.13.7 with stdout redirected directly to a binary file. Exit status was 0. Windows GetProcessTimes reported 0.609375 CPU seconds (kernel plus user). GetProcessMemoryInfo reported a peak working set of 15,482,880 bytes and peak pagefile usage of 9,179,136 bytes. The run met both limits of 60 CPU seconds and 256 MiB.

For each ordered list of bands, including repeats, I summed pointwise distances and multiplied by the range denominator. For each rate numerator j, direct minimization at all grid keys gave a tuple used to group lists. All realizations contributed their actual minimum bills to their groups, including lists with identical profiles. Within a group the lowest and highest bills attain its spread. The highest bill also attains its worst loss because all members share the same quoted minimum. I maximized these two differences separately over groups.

| N | Denominator | Ordered lists | Distinct profiles | Tariffs | Output pairs | Loss greater than spread |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 2 | 1,000 | 170 | 256 | 2,048 | 518 |
| 4 | 3 | 225 | 105 | 243 | 1,944 | 768 |

Each output pair gives scaled spread followed by scaled loss. Tariffs are lexicographic with key zero first and j runs from 0 through 7 within each tariff. All 56 flat-tariff cases had zero loss. Spread equaled loss at all 1,753 integer-rate cases. All strict gaps occurred at fractional rates. This check covers the two finite grids only. The independent comparison is left to the coordinator.

The SHA-256 of raw.json on Windows is `f6efeb0bf4f9f6679b806b00c2a525376424fc8055af228fc4431df923cedba7`.
