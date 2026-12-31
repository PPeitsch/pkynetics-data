"""Re-export the original Duran instrument table without rounding its values."""

import csv
from pathlib import Path

FILES = Path(__file__).resolve().parents[1] / "files"
COLUMNS = [
    "Time (s)",
    "Furnace Temperature (°C)",
    "Sample Temperature (°C)",
    "TG (mg)",
    "HeatFlow (mW)",
]

with (FILES / "dsc_setaram_duran.txt").open(encoding="utf-16") as source:
    for line in source:
        if line.split() == ["Index", "Time", "Furnace", "Sample", "TG", "HeatFlow"]:
            break
    else:
        raise ValueError("Setaram column header missing")

    with (
        (FILES / "dsc_setaram_duran.csv").open("w", encoding="latin-1", newline="") as dsc,
        (FILES / "tga_setaram_duran.csv").open("w", encoding="latin-1", newline="") as tga,
    ):
        dsc_rows = csv.writer(dsc, delimiter=";", lineterminator="\n")
        tga_rows = csv.writer(tga, delimiter=";", lineterminator="\n")
        dsc_rows.writerow(COLUMNS)
        tga_rows.writerow(COLUMNS[:-1])
        for line in source:
            if line.strip():
                _, time, furnace, sample, tg, heat = line.split()
                row = [v.replace(".", ",") for v in (time, furnace, sample, tg, heat)]
                dsc_rows.writerow(row)
                tga_rows.writerow(row[:-1])
