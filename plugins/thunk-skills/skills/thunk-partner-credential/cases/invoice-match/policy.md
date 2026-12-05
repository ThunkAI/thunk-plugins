# Harbor & Vale Manufacturing: accounts payable matching policy

Every supplier invoice is checked against its purchase order (PO), the goods received and the
register of invoices already paid. Apply the rules **in order**: the first rule that applies
decides the invoice.

1. **Duplicate.** If the register of paid invoices already has this **supplier ID** with this
   **invoice number**, the status is `Duplicate` and the route is `Reject`. The same invoice
   number from a different supplier is not a duplicate.
2. **No purchase order.** If the invoice gives no PO number, or the PO number is not in the PO
   list, or the PO belongs to a different supplier, the status is `NoPO` and the route is
   `APReview`.
3. **Closed purchase order.** If the PO's status is `Closed`, the status is `ClosedPO` and the
   route is `APReview`.
4. **Quantity variance.** If, for any invoice line, the quantity invoiced is more than the
   quantity received for that item on that PO (an item not on the PO counts as none received),
   the status is `QuantityVariance` and the route is `Buyer`.
5. **Price variance.** If, for any invoice line, the unit price is more than 2% above the PO's
   unit price for that item (the PO price × 1.02, rounded to the cent, is still within
   tolerance), the status is `PriceVariance` and the route is `Buyer`.
6. **Matched, within the limit.** Otherwise the status is `Matched`. If the invoice total is
   **$10,000.00 or less**, the route is `AutoApprove`.
7. **Matched, over the limit.** If the total is more than $10,000.00, the route is `APReview`:
   the AP manager approves every payment over the limit.

## Variance amount

For rules 1 to 3 the variance amount is `0`.

For rules 4 to 7 it is the invoice total minus the amount the PO supports. The amount the PO
supports is, summed over the invoice lines, the smaller of the quantity invoiced and the
quantity received, times the PO unit price (an item not on the PO supports nothing). Round to
the cent. A matched invoice priced within tolerance can have a small positive variance.

## Explanation

Say which rule applied and give the figures that decided it (for example the PO price and the
invoiced price, or the quantities). Keep it to two or three sentences a clerk can check against
the PO.
