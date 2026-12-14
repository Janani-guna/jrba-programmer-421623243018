<<<<<<< HEAD
# JRBA Software Programmer

This Python project implements algorithms, parcel classes, a CSV command-line tool, and monthly billing utilities for Vaigai Parcel Service.

## Requirements

- Python 3.10 or newer
- pytest

## Installation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pytest
```

## Run Tests

```powershell
python -m pytest -v
```

## CLI Commands

| Command | What it does | Exit codes |
|---|---|---|
| `python vps.py summary <bookings.csv>` | Prints valid, rejected, charge, and service counts | 0 on success; 1 for a missing file |
| `python vps.py export <bookings.csv> <output.json>` | Exports valid parcels and rejected rows to JSON | 0 on success; 1 for a missing file |
| `python vps.py route <from> <to> [--roads <file>]` | Finds the shortest route using Dijkstra's algorithm | 0 on success or no route; 1 for missing roads or unknown town |
=======
# jrba-programmer-421623243018
>>>>>>> f1fe626e26e7e0e4ab424bca97b6cd794e8aab90
