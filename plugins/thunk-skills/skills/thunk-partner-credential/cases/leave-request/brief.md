# Case: employee leave requests

**Customer:** Larkspur Health, People Operations (fictional).

## The situation

Larkspur Health runs clinics with about 1,200 staff. Leave requests arrive as emails to the HR
inbox, about 600 a month. An HR coordinator looks up the employee, counts the working days,
checks the balance and the notice, applies the clinical staffing rule, and approves, refuses or
passes the request on. Counting days around holidays is where most mistakes happen, and
clinic managers complain that requests sit for days.

They want a thunk that decides every request under the leave policy (`policy.md`), counts the
working days correctly, and passes on to a person only what the policy says a person decides.

## What you are given

| File | What it is |
| --- | --- |
| `policy.md` | The leave policy, with the 2027 holidays. It is the rule book: the thunk must follow it exactly |
| `employees.csv` | The roster: employee ID, name, hire date, clinical or office role, vacation and sick balances in working days, manager |
| `examples.json` | Six requests with the outputs the policy gives and the rule that decided each |

Load the roster and the policy into the thunk so its steps can use them. The thunk calls no
outside system.

## The contract

The grader starts work items with exactly these input properties, and reads exactly these output
properties. Names, types and allowed values must match; you may add any other properties.

**Input**

| Property | Type | What it holds |
| --- | --- | --- |
| `requestText` | Long text | The request email, with the date it was sent |

**Output**

| Property | Type | Allowed values |
| --- | --- | --- |
| `decision` | Choice | `Approve`, `Deny`, `NeedsManager`, `NeedsHR` |
| `workingDays` | Number | Whole working days in the request (see the policy) |
| `reason` | Long text | The rule that decided it and the figures behind it, for the employee and HR |

All three outputs must be filled before any step that waits on a person.

## Requirements beyond the contract

- A `NeedsManager` request waits for the employee's manager to approve or refuse it; a
  `NeedsHR` request waits for an HR coordinator. (Any participant will do for the exam.)
- Working days are counted the same way every time, whatever the model.
- The thunk has at least five test work items with their expected outputs, including the six
  examples, and they pass.
- The thunk passes the design review with no critical finding, and you have run the readiness
  check.
