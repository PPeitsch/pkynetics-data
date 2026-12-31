# pkynetics-data

Example thermal-analysis data for [pkynetics](https://github.com/PPeitsch/pkynetics).

These files are **not** part of the `pkynetics` distribution. The library fetches them on
demand with [`pooch`](https://www.fatiando.org/pooch/), verifies them by SHA256 and caches
them in the user's cache directory:

```python
import pkynetics.data as data

path = data.fetch("dilatometry_zry4_heating.asc")
```

You never need to clone this repository to use them.

## Why a separate repository

The data weigh about 11 MB, against ~3000 lines of code, and every release published to PyPI
keeps its copy of them forever. They also have their own life cycle — runs get added, corrected
and cited — which has no reason to drag a version of the library with it.

## Versioning

Each release is a version of the **data set**, tagged `v1`, `v2`, … and independent of the
library's version. Releases are **immutable**: adding a run means a new tag and a new registry
entry, never replacing a published file. Replacing one would break the hashes recorded by
every already-released version of `pkynetics`.

Files are attached as individual assets rather than a zip, so `pooch` verifies them one by one
and a new file does not force everyone to re-download the rest.

## The files

### Dilatometry — Bähr DIL 805, Zircaloy-4

Quenching dilatometer, `.asc` export, Latin-1, decimal comma. Columns: index, time (s),
temperature (°C), relative change in length (%), differential change in length.

| File | Size | Run |
|---|---|---|
| `dilatometry_zry4_heating.asc` | 49.6 KB | Zry-4 M3, heating 400 °C → 1000 °C at 10 °C/s. Trimmed to the 630-1000 °C segment. Contains the alpha→beta transformation at ~855-935 °C. |
| `dilatometry_zry4_cooling.asc` | 332 KB | Zry-4 M11, 25 °C → 1050 °C at 0.5 °C/s, 5 min hold, cooling at 0.5 °C/s. The cooling leg carries the beta→alpha transformation from ~945 to ~760 °C. |

> The full cooling curve (1050 → 71 °C) cannot be analysed in one pass: with the default
> `margin=0.2` the first 20 % of the range already contains the transformation. Restrict the
> range (e.g. 1040-700 °C) before analysing.

### DSC / TGA — Setaram

`.txt` exports are **UTF-16LE** (the Duran file includes a BOM); the `.csv` views are
Latin-1 with `;` separators and decimal commas.

| File | Size | Run |
|---|---|---|
| `dsc_setaram_duran.txt` | 2.39 MB | Duran glass, MAC250-MS20 cell, 34.04 mg, 2024-07-26. Simultaneous TG + heat flow. |
| `dsc_setaram_duran.csv` | 630 KiB | All 13,002 readings from the TXT file, converted to CSV without rounding: time, furnace and sample temperature, TG, heat flow. |
| `tga_setaram_duran.csv` | 496 KiB | The same 13,002 readings, without the heat-flow column. |

The v1 CSVs contain invalid decimal strings and differ from the TXT in sampling
interval and initial readings; their original uncorrupted measurements are not available
in this repository. In v2, both CSVs are derived views of the intact TXT run, not guessed
repairs of the v1 numbers. The original TXT and all other files are unchanged.
`python scripts/export_setaram_csv.py` reproduces the CSVs from the original text without
rounding. The previous release remains immutable.

### Heat capacity — Setaram, three-step method

The three runs of a single Cp determination (sapphire reference, empty-crucible baseline and
sample), recorded 2025-01-08. They are meant to be used together.

| File | Size | Step |
|---|---|---|
| `cp_setaram_sapphire.txt` | 2.54 MB | Sapphire reference |
| `cp_setaram_zero.txt` | 2.54 MB | Blank / zero run |
| `cp_setaram_sample.txt` | 2.53 MB | Sample (AlM1) |

### DSC — TA Instruments

| File | Size | Run |
|---|---|---|
| `dsc_tainstruments_eicosane.txt` | 537 KB | Eicosane, 9.00 mg, 2920 MDSC V2.6A, aluminium hermetic pan, nitrogen 50 mL/min. Universal Analysis text export; exotherm up. |

## Provenance and license

All runs were recorded on the instruments named above and are released, like `pkynetics`
itself, under the [MIT License](LICENSE). Operator names appear in some instrument
headers, which remain verbatim in the raw files. The original instrument exports are
byte-identical; the two derived CSV views are documented above.
