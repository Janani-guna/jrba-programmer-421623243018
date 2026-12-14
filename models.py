"""Parcel classes and parcel Hub for Vaigai Parcel Service."""

import math
import re


class InvalidStatusError(Exception):
    """Raised when a parcel status change is not allowed."""


class Parcel:
    """Base parcel with shared validation and status behavior."""

    def __init__(self, parcel_id, sender, destination, weight_kg):
        if not isinstance(parcel_id, str) or not re.fullmatch(r"VPS\d{4}", parcel_id):
            raise ValueError("Invalid parcel id: " + str(parcel_id))
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender must not be empty")
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination must not be empty")
        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError("Weight must be a number")
        if weight_kg <= 0 or weight_kg > 30:
            raise ValueError("Weight must be more than 0 and at most 30")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        """Return the weight rounded up, with a minimum of 1 kg."""
        return max(math.ceil(self.weight_kg), 1)

    def charge(self):
        """Return the charge for this parcel."""
        raise NotImplementedError

    def advance(self):
        """Move the parcel to the next delivery status."""
        next_status = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED",
        }
        if self.status not in next_status:
            raise InvalidStatusError("Cannot advance parcel from " + self.status)
        self.status = next_status[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        """Mark an in-transit parcel as returned."""
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError("Cannot return parcel from " + self.status)
        self.status = "RETURNED"
        self.history.append(self.status)

    def to_dict(self):
        """Return a JSON-compatible parcel dictionary."""
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge(),
        }

    def __repr__(self):
        return "{}('{}', '{}', {} kg, {})".format(
            type(self).__name__,
            self.parcel_id,
            self.destination,
            self.weight_kg,
            self.status,
        )


class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25


def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create the parcel subclass named by service."""
    if not isinstance(service, str):
        raise ValueError("Unknown service: " + str(service))
    normalized = service.strip().lower()
    classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel,
    }
    if normalized not in classes:
        raise ValueError("Unknown service: " + service.strip())
    return classes[normalized](parcel_id, sender, destination, weight_kg)


class Hub:
    """Stores parcels by parcel id."""

    def __init__(self, name):
        self.name = name
        self._parcels = {}

    def add(self, parcel):
        if parcel.parcel_id in self._parcels:
            raise ValueError("Duplicate parcel id: " + parcel.parcel_id)
        self._parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        return self._parcels.get(parcel_id)

    def parcels_for(self, destination):
        return [
            parcel
            for parcel in self._parcels.values()
            if parcel.destination == destination
        ]

    def count_by_status(self):
        counts = {}
        for parcel in self._parcels.values():
            counts[parcel.status] = counts.get(parcel.status, 0) + 1
        return counts

    def total_revenue(self):
        return sum(
            parcel.charge()
            for parcel in self._parcels.values()
            if parcel.status != "RETURNED"
        )

    def __len__(self):
        return len(self._parcels)

    def __iter__(self):
        return iter(self._parcels.values())
