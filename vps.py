"""Vaigai Parcel Service command-line tool."""

import argparse
import csv
import json
import os
import sys

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


def load_bookings(path):
    """Load valid parcels and rejected booking rows from a CSV file."""
    hub = Hub("Vaigai Parcel Service")
    rejected = []

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            line = reader.line_num
            if not row or all(not value.strip() for value in row):
                continue

            values = [value.strip() for value in row]
            if len(values) != 5:
                rejected.append({"line": line, "reason": "Expected 5 values"})
                continue

            parcel_id, sender, destination, weight_text, service = values
            try:
                weight = float(weight_text)
            except (TypeError, ValueError):
                rejected.append({"line": line, "reason": "Weight must be a number"})
                continue

            try:
                parcel = make_parcel(parcel_id, sender, destination, weight, service)
                hub.add(parcel)
            except ValueError as error:
                rejected.append({"line": line, "reason": str(error)})

    return hub, rejected


def load_roads(path):
    rows = []
    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append((row["from"].strip(), row["to"].strip(), int(row["km"])))
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description="Vaigai Parcel Service tools")
    subparsers = parser.add_subparsers(dest="command", required=True)

    summary = subparsers.add_parser("summary")
    summary.add_argument("bookings")

    export = subparsers.add_parser("export")
    export.add_argument("bookings")
    export.add_argument("output")

    route = subparsers.add_parser("route")
    route.add_argument("from_town")
    route.add_argument("to_town")
    route.add_argument("--roads", default="data/roads.csv")

    args = parser.parse_args(argv)

    if args.command == "summary":
        try:
            hub, rejected = load_bookings(args.bookings)
        except FileNotFoundError:
            print("Error: file not found: " + args.bookings, file=sys.stderr)
            return 1
        counts = {"express": 0, "fragile": 0, "standard": 0}
        for parcel in hub:
            counts[parcel.service] += 1
        print("Valid bookings: " + str(len(hub)))
        print("Rejected rows: " + str(len(rejected)))
        print("Total charge: Rs " + str(hub.total_revenue()))
        print(
            "By service: express={express}, fragile={fragile}, standard={standard}".format(
                **counts
            )
        )
        return 0

    if args.command == "export":
        try:
            hub, rejected = load_bookings(args.bookings)
        except FileNotFoundError:
            print("Error: file not found: " + args.bookings, file=sys.stderr)
            return 1

        folder = os.path.dirname(args.output)
        if folder:
            os.makedirs(folder, exist_ok=True)
        report = {
            "valid_count": len(hub),
            "rejected": rejected,
            "total_charge": hub.total_revenue(),
            "parcels": [parcel.to_dict() for parcel in hub],
        }
        with open(args.output, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=2)
        print("Wrote " + args.output + " (" + str(len(hub)) + " parcels)")
        return 0

    try:
        rows = load_roads(args.roads)
    except FileNotFoundError:
        print("Error: file not found: " + args.roads, file=sys.stderr)
        return 1

    graph = build_graph(rows)
    try:
        distance, towns = shortest_route(graph, args.from_town, args.to_town)
    except ValueError as error:
        print("Error: " + str(error), file=sys.stderr)
        return 1
    if distance is None:
        print("No route from " + args.from_town + " to " + args.to_town)
    else:
        print(" -> ".join(towns) + " (" + str(distance) + " km)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
