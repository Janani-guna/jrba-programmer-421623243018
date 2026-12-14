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
