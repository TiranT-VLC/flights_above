#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Make aircraft_years.bin, the build years Flights Above shows as an aircraft's age.

The live flight services send no build year. The OpenSky Network's aircraft database has it
for many aircraft. Download that database as CSV from

    https://opensky-network.org/datasets/metadata/

(any of its aircraft database files: aircraftDatabase.csv, or the newer
aircraft-database-complete-YYYY-MM.csv; .csv, .csv.gz or .zip), then run

    python make_years_db.py aircraft-database-complete-2025-08.csv

and copy the result to the Kode Dot:

    python KodeOS/tools/kcli.py -p PORT file-put aircraft_years.bin /storage/aircraft_years.bin

(or /sdcard/aircraft_years.bin for the SD card). Flights Above reads it at start.

The file: "KYR1", the record count (uint32, little endian), then one record per aircraft,
sorted by address, 4 bytes each: the ICAO 24-bit address (3 bytes, big endian) and the build
year minus 1900 (1 byte).

The Kode Dot's internal storage is 2 MB, shared with kodeOS. When the file would be larger than
--max-kb, the US block (A00000-AFFFFF, mostly light aircraft) is left out first; --keep-us keeps it
(put the file on the SD card then).

Only the Python standard library is needed.
"""
import argparse
import csv
import datetime
import gzip
import io
import os
import re
import struct
import sys
import zipfile

MAGIC = b"KYR1"
BASE_YEAR = 1900
FIRST_YEAR = 1930
US_BLOCK = (0xA00000, 0xAFFFFF)
YEAR_COLUMNS = ("built", "firstflightdate", "year", "yearbuilt", "year_built")
HEX_COLUMNS = ("icao24", "icao", "hex", "modes", "mode_s")


def open_text(path):
    """The CSV as text, whatever it came in: .csv, .csv.gz or a .zip holding one."""
    if path.lower().endswith(".gz"):
        return io.TextIOWrapper(gzip.open(path, "rb"), encoding="utf-8", errors="replace", newline="")
    if path.lower().endswith(".zip"):
        zf = zipfile.ZipFile(path)
        names = [n for n in zf.namelist() if n.lower().endswith(".csv")]
        if not names:
            sys.exit("make_years_db: no .csv inside " + path)
        return io.TextIOWrapper(zf.open(names[0]), encoding="utf-8", errors="replace", newline="")
    return open(path, encoding="utf-8", errors="replace", newline="")


def year_of(text, latest):
    """The first four-digit year in a date such as 2014-03-01, or None."""
    m = re.search(r"(19|20)\d\d", text or "")
    if not m:
        return None
    y = int(m.group(0))
    if FIRST_YEAR <= y <= latest:
        return y
    return None


def read_years(path):
    """{address: year} from the CSV."""
    latest = datetime.date.today().year + 1
    with open_text(path) as f:
        head = f.readline()
        quote = "'" if head.count("'") > head.count('"') else '"'
        names = [h.strip().strip("'\"").lower() for h in next(csv.reader([head], quotechar=quote))]
        hex_col = next((names.index(c) for c in HEX_COLUMNS if c in names), None)
        year_cols = [names.index(c) for c in YEAR_COLUMNS if c in names]
        if hex_col is None or not year_cols:
            sys.exit("make_years_db: no icao24 column or no built / firstFlightDate column in " + path)
        years = {}
        rows = 0
        for row in csv.reader(f, quotechar=quote):
            rows += 1
            if len(row) <= hex_col:
                continue
            h = row[hex_col].strip().lower()
            if not re.fullmatch(r"[0-9a-f]{6}", h):
                continue
            y = None
            for c in year_cols:
                if c < len(row):
                    y = year_of(row[c], latest)
                    if y:
                        break
            if y:
                years[int(h, 16)] = y
    print(f"{rows} aircraft read, {len(years)} with a build year")
    return years


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("csv", help="the OpenSky aircraft database: .csv, .csv.gz or .zip")
    ap.add_argument("-o", "--out", default="aircraft_years.bin", help="the file to write (default: %(default)s)")
    ap.add_argument("--max-kb", type=int, default=900,
                    help="largest file for the internal storage, KB (default: %(default)s)")
    ap.add_argument("--keep-us", action="store_true", help="keep the US block whatever the size (for the SD card)")
    args = ap.parse_args()

    years = read_years(args.csv)
    size_kb = (8 + 4 * len(years)) / 1024
    if size_kb > args.max_kb and not args.keep_us:
        before = len(years)
        years = {a: y for a, y in years.items() if not (US_BLOCK[0] <= a <= US_BLOCK[1])}
        print(f"over {args.max_kb} KB: left out {before - len(years)} US aircraft (--keep-us keeps them)")
    with open(args.out, "wb") as out:
        out.write(MAGIC)
        out.write(struct.pack("<I", len(years)))
        for a in sorted(years):
            out.write(struct.pack(">I", a)[1:])
            out.write(bytes([years[a] - BASE_YEAR]))
    size_kb = os.path.getsize(args.out) / 1024
    print(f"{args.out}: {len(years)} aircraft, {size_kb:.0f} KB")
    if size_kb > args.max_kb:
        print("Larger than the internal storage should hold: copy it to the SD card (/sdcard/aircraft_years.bin).")


if __name__ == "__main__":
    main()
