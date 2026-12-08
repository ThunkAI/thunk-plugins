# Case: supplier invoice three-way match

**Customer:** Harbor & Vale Manufacturing, Accounts Payable (fictional).

## The situation

Harbor & Vale's AP team of six receives about 2,500 supplier invoices a month by email. A clerk
reads each one, finds the purchase order, checks what the warehouse received, compares prices,
and either approves it for payment or sends it to someone else. It takes about 12 minutes an
invoice, duplicates slip through a few times a quarter, and the AP manager wants the clerks to
spend their time on the exceptions.

They want a thunk that checks each invoice against the purchase orders, the goods receipts and
the paid-invoice register, decides what happens to it under their AP policy (`policy.md`), and
explains its decision so a clerk can check it in seconds.

## What you are given

| File | What it is |
| --- | --- |
| `policy.md` | The AP policy. It is the rule book: the thunk must follow it exactly |
| `purchase_orders.csv` | One row per purchase order line: PO number, supplier, item, quantity ordered, unit price, status |
| `goods_receipts.csv` | Quantity received per PO line |
| `paid_invoices.csv` | Invoices already paid, by supplier and invoice number |
| `examples.json` | Six invoices with the outputs the policy gives and the rule that decided each |

Load the three spreadsheets and the policy into the thunk so its steps can use them (a content
folder, a spreadsheet lookup or another way you choose). The thunk calls no outside system.

## The contract

The grader starts work items with exactly these input properties, and reads exactly these output
properties. Names, types and allowed values must match; you may add any other properties.

**Input**

| Property | Type | What it holds |
| --- | --- | --- |
| `invoiceText` | Long text | The invoice as text, as it arrived |

**Output**

| Property | Type | Allowed values |
| --- | --- | --- |
| `matchStatus` | Choice | `Matched`, `PriceVariance`, `QuantityVariance`, `NoPO`, `ClosedPO`, `Duplicate` |
| `route` | Choice | `AutoApprove`, `APReview`, `Buyer`, `Reject` |
| `varianceAmount` | Number | US dollars, to the cent (see the policy) |
| `explanation` | Long text | Which rule applied and the figures behind it, for the clerk |

All four outputs must be filled before any step that waits on a person.

## Requirements beyond the contract

- An invoice routed to `APReview` waits for the AP manager to approve or reject it in the thunk.
- An invoice routed to `Buyer` is assigned to the buyer for that supplier to resolve. (Any
  participant will do for the exam.)
- A `Reject` invoice is closed with its explanation; it is never paid.
- The thunk has at least five test work items with their expected outputs, including the six
  examples, and they pass.
- The thunk passes the design review with no critical finding, and you have run the readiness
  check.
