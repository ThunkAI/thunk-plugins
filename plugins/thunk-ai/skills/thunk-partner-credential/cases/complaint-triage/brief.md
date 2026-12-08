# Case: bank customer complaint triage

**Customer:** Cedar Ridge Bank, Customer Complaints (fictional).

## The situation

Cedar Ridge Bank receives about 1,800 written complaints a month through its website and email.
A team of analysts reads each one, decides what it is about, whether it is a regulatory
complaint, how serious it is and when the customer must hear back. Mistakes are costly: a
regulatory complaint handled as an ordinary one is a finding in the next audit, and a vulnerable
customer left waiting ten days becomes a story.

They want a thunk that triages every complaint under the complaints policy (`policy.md`),
writes a short summary for the analyst, and makes sure every High complaint is reviewed by a
complaints officer before anyone replies.

## What you are given

| File | What it is |
| --- | --- |
| `policy.md` | The complaints policy. It is the rule book: the thunk must follow it exactly |
| `examples.json` | Six complaints with the outputs the policy gives and why |

Load the policy into the thunk so its steps can use it. The thunk calls no outside system.

## The contract

The grader starts work items with exactly these input properties, and reads exactly these output
properties. Names, types and allowed values must match; you may add any other properties.

**Input**

| Property | Type | What it holds |
| --- | --- | --- |
| `complaintText` | Long text | The complaint as the customer wrote it, with their name |

**Output**

| Property | Type | Allowed values |
| --- | --- | --- |
| `category` | Choice | `Fees`, `Fraud`, `Payments`, `AccountAccess`, `Lending`, `Service` |
| `isRegulatory` | Yes/No | |
| `severity` | Choice | `High`, `Medium`, `Low` |
| `responseDueDays` | Number | Whole days (see the policy) |
| `summary` | Long text | Two or three sentences for the analyst: what happened, what the customer wants, and why it was triaged this way |

All five outputs must be filled before any step that waits on a person.

## Requirements beyond the contract

- A `High` complaint waits for a complaints officer to review the triage before the work item
  is complete. (Any participant will do for the exam.)
- Complaint text is customer data: the thunk must not send it anywhere outside the thunk.
- The thunk has at least five test work items with their expected outputs, including the six
  examples, and they pass.
- The thunk passes the design review with no critical finding, and you have run the readiness
  check.
