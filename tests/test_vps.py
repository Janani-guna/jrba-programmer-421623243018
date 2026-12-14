import pytest

import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out


def test_chargeable_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5


def test_parse_amount():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980


def test_discount_boundaries():
    assert billing.discount_percent(4999) == 0
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(19999) == 5
    assert billing.discount_percent(20000) == 10


def test_fresh_invoice_line_list():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)
    assert first == [{"description": "Parcel VPS1001", "amount": 100}]
    assert second == [{"description": "Parcel VPS1002", "amount": 90}]


def test_invoice_total():
    lines = [{"amount": 3000}, {"amount": 2500}]
    assert billing.invoice_total(lines) == {
        "subtotal": 5500, "discount": 275, "gst": 940, "total": 6165
    }


def test_merge_sort_stable():
    rows = [("VPS1003", "Karur"), ("VPS1001", "Madurai"),
            ("VPS1002", "Thanjavur"), ("VPS1011", "Madurai")]
    result = algorithms.merge_sort(rows, key=lambda row: row[1])
    assert [row[0] for row in result] == [
        "VPS1003", "VPS1001", "VPS1011", "VPS1002"
    ]


def test_merge_sort_does_not_change_input():
    items = [42, 7, 19, 7, 3, 25]
    assert algorithms.merge_sort(items) == [3, 7, 7, 19, 25, 42]
    assert items == [42, 7, 19, 7, 3, 25]


def test_duplicate_and_top_k():
    assert algorithms.find_duplicates(["VPS1002", "VPS1005", "VPS1002"]) == ["VPS1002"]
    parcels = [("VPS1003", 12), ("VPS1013", 12), ("VPS1012", 18.4)]
    assert algorithms.top_k_heaviest(parcels, 2) == ["VPS1012", "VPS1003"]


def test_routes():
    graph = algorithms.build_graph([("A", "B", 3), ("B", "C", 4), ("X", "Y", 2)])
    assert algorithms.shortest_route(graph, "A", "C") == (7, ["A", "B", "C"])
    assert algorithms.shortest_route(graph, "A", "Y") == (None, [])


def test_unknown_town():
    with pytest.raises(ValueError, match="Unknown town: Trichy"):
        algorithms.shortest_route({"Madurai": {}}, "Trichy", "Madurai")


def test_parcel_status_and_history():
    parcel = models.make_parcel("VPS1001", "A", "Madurai", 2.5, "standard")
    parcel.advance()
    parcel.advance()
    parcel.advance()
    assert parcel.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED"]
    with pytest.raises(models.InvalidStatusError):
        parcel.advance()


def test_hub_duplicate_and_revenue():
    hub = models.Hub("Main")
    parcel = models.make_parcel("VPS1002", "A", "Thanjavur", 0.8, "express")
    hub.add(parcel)
    with pytest.raises(ValueError, match="Duplicate parcel id: VPS1002"):
        hub.add(parcel)
    assert len(hub) == 1
    assert hub.find("VPS9999") is None


def test_load_bookings():
    hub, rejected = vps.load_bookings("data/bookings.csv")
    assert len(hub) == 11
    assert [row["line"] for row in rejected] == [5, 9, 10, 12, 13, 18, 20]


def test_export(tmp_path):
    output = tmp_path / "nested" / "report.json"
    assert vps.main(["export", "data/bookings.csv", str(output)]) == 0
    import json
    with open(output, "r", encoding="utf-8") as file:
        report = json.load(file)
    assert report["valid_count"] == 11
