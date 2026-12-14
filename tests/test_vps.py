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


def test_chargeable_weight_uses_higher_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5


def test_parse_amount_removes_currency_and_commas():
    assert billing.parse_amount("Rs 1,250") == 1250


def test_discount_slabs_include_boundary_amounts():
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(20000) == 10


def test_add_line_starts_new_list_without_lines_argument():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)
    assert len(first) == 1
    assert len(second) == 1


def test_invoice_total_includes_every_line():
    result = billing.invoice_total([{"amount": 3000}, {"amount": 2500}])
    assert result == {"subtotal": 5500, "discount": 275, "gst": 940, "total": 6165}


def test_merge_sort_is_stable():
    rows = [("VPS1003", "Karur"), ("VPS1001", "Madurai"),
            ("VPS1002", "Thanjavur"), ("VPS1011", "Madurai")]
    result = algorithms.merge_sort(rows, key=lambda row: row[1])
    assert [row[0] for row in result] == ["VPS1003", "VPS1001", "VPS1011", "VPS1002"]


def test_merge_sort_does_not_change_input():
    items = [42, 7, 19, 7, 3, 25]
    result = algorithms.merge_sort(items)
    assert result == [3, 7, 7, 19, 25, 42]
    assert items == [42, 7, 19, 7, 3, 25]


def test_find_duplicates():
    assert algorithms.find_duplicates(["VPS1002", "VPS1005", "VPS1002"]) == ["VPS1002"]


def test_top_k_with_ties():
    parcels = [("VPS1003", 12), ("VPS1013", 12), ("VPS1012", 18.4)]
    assert algorithms.top_k_heaviest(parcels, 2) == ["VPS1012", "VPS1003"]


def test_shortest_route_and_no_route():
    graph = algorithms.build_graph([
        ("A", "B", 3),
        ("B", "C", 4),
        ("X", "Y", 2),
    ])
    assert algorithms.shortest_route(graph, "A", "C") == (7, ["A", "B", "C"])
    assert algorithms.shortest_route(graph, "A", "Y") == (None, [])


def test_unknown_route_town():
    with pytest.raises(ValueError, match="Unknown town: Trichy"):
        algorithms.shortest_route({"Madurai": {}}, "Trichy", "Madurai")


def test_parcel_validation_and_status():
    with pytest.raises(ValueError):
        models.make_parcel("VPS12", "A", "B", 2, "standard")
    parcel = models.make_parcel("VPS1001", "A", "Madurai", 2.5, "standard")
    parcel.advance()
    parcel.advance()
    parcel.advance()
    with pytest.raises(models.InvalidStatusError):
        parcel.advance()


def test_hub_duplicate_and_returned_revenue():
    hub = models.Hub("Main")
    parcel = models.make_parcel("VPS1002", "A", "Thanjavur", 0.8, "express")
    hub.add(parcel)
    with pytest.raises(ValueError, match="Duplicate parcel id: VPS1002"):
        hub.add(parcel)
    parcel.advance()
    parcel.mark_returned()
    assert hub.total_revenue() == 0


def test_load_bookings(tmp_path=None):
    hub, rejected = vps.load_bookings("data/bookings.csv")
    assert len(hub) == 11
    assert [row["line"] for row in rejected] == [5, 9, 10, 12, 13, 18, 20]


def test_export_command(tmp_path):
    output = tmp_path / "nested" / "report.json"
    assert vps.main(["export", "data/bookings.csv", str(output)]) == 0
    import json
    with open(output, "r", encoding="utf-8") as file:
        report = json.load(file)
    assert report["valid_count"] == 11
    assert report["parcels"][0]["parcel_id"] == "VPS1001"
