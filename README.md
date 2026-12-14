# JRBA Software Programmer

This project implements parcel algorithms, parcel models, a CSV command-line tool, and billing utilities for Vaigai Parcel Service.

## Commands

| Command | What it does | Exit codes |
|---|---|---|
| `python vps.py summary <bookings.csv>` | Prints valid, rejected, charge, and service counts | 0 on success; 1 for a missing file |
| `python vps.py export <bookings.csv> <output.json>` | Exports valid parcels and rejected rows to JSON | 0 on success; 1 for a missing file |
| `python vps.py route <from> <to> [--roads <file>]` | Finds the shortest route using Dijkstra's algorithm | 0 on success or no route; 1 for missing roads or unknown town |
