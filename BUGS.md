# Billing Bugs Fixed

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | round_up_kg | Rounded 2.3 kg down to 2 | Used int() instead of ceiling | Used math.ceil() and a minimum of 1 | A failing pytest test for 2.3 |
| 2 | chargeable_weight | Returned the lower volumetric or actual weight | Used min() instead of max() | Selected max(actual_kg, volumetric) before rounding | Tested actual and volumetric examples |
| 3 | parse_amount | Commas caused an integer conversion error | Did not remove commas | Removed Rs and commas before conversion | A pytest test with "Rs 1,250" |
| 4 | discount_percent | 5000 and 20000 boundaries received no discount | Tested with strict > instead of >= | Changed discount slab checks to >= | Boundary-value pytest tests |
| 5 | add_line | Calls shared a mutable default list | Used lines=[] | Used lines=None and created a new list | Two sequential calls leaked the first line |
| 6 | invoice_total | The first invoice line was omitted | Looped from index 1 | Iterated over every invoice line | The 5500 subtotal pytest test failed |
