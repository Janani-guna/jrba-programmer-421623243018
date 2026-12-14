# Billing Bugs

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | round_up_kg | Rounds down instead of up | Uses int() | Use math.ceil() and minimum 1 | Failing boundary test |
| 2 | chargeable_weight | Uses the lower weight | Uses min() instead of max() | Use max(actual_kg, volumetric) | Failing volumetric test |
| 3 | parse_amount | Fails on comma separators | Does not remove commas | Remove Rs and commas before int() | Failing Rs 1,250 test |
| 4 | discount_percent | Boundary amounts receive no discount | Uses > instead of >= | Compare with >= | Boundary pytest tests |
| 5 | add_line | Separate calls share invoice lines | Uses a mutable default list | Use lines=None and create a new list | Sequential call test |
| 6 | invoice_total | Omits the first invoice line | Loops from index 1 | Iterate over every line | Subtotal test |
