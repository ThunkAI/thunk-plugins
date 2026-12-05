<!-- GENERATED, DO NOT EDIT: built from the Thunk.AI help article `solution-partner-training-curriculum`. Edits here are overwritten and never committed; change the article in the source repository instead. -->

> Help articles bundled in this skill's folder: `train-a-solution-partner` is `SKILL.md`.

## Capstone

About 2 hours. A full build, start to finish, in the format of the credential exam's practical, on a practice case that is not in the exam.

### The practice case

**Northgate Travel pre-approval** (made up). Employees email a travel request with the destination, dates, the date they sent it and the cost of each item. The thunk decides under this policy, applying the rules in order:

1. If the destination is on the restricted list (Ruritania, Freedonia): `Deny`.
2. If the total cost (the sum of every item) is more than $5,000: `NeedsFinance`.
3. If the request was sent less than 7 days before departure: `NeedsManager`.
4. If any hotel's nightly rate is more than $250: `NeedsManager`.
5. Otherwise: `Approve`.

Input property `travelRequestText` (long text). Output properties `decision` (choice: `Approve`, `NeedsManager`, `NeedsFinance`, `Deny`), `totalCost` (number) and `reason` (long text). A `NeedsManager` or `NeedsFinance` request waits for a person.

| Request | `decision` | `totalCost` |
| --- | --- | --- |
| Chicago, sent 1 March 2027, leaving 20 March: flight $420, 3 nights at $189 | `Approve` | 987 |
| London, sent 1 March, leaving 31 March: flight $1,450, 5 nights at $310 | `NeedsManager` | 3,000 |
| Tokyo, sent 1 April, leaving 15 May: flight $2,900, 6 nights at $240, conference fee $900 | `NeedsFinance` | 5,240 |
| Freedonia, sent 1 April, leaving 1 June: flight $1,100, 4 nights at $150 | `Deny` | 1,700 |
| Denver, sent 2 June, leaving 6 June: flight $380, 2 nights at $160 | `NeedsManager` | 700 |

### Lab

1. The partner builds `Capstone: travel pre-approval` with you as their FDA. You follow their direction and do not suggest a design unless they ask.
2. They load the policy, write test work items for the five requests above and at least three of their own on the rules' boundaries, and make them pass.
3. They run the design review and the readiness check and fix what they choose.
4. You ask four questions in the style of the exam's design defense (see `run-the-solution-partner-credential-exam`) about their thunk, and give feedback on each answer.

### Check

1. Which part of your thunk would you least trust in production, and what would you do about it?
2. What would you change if the policy added "and any first-class flight needs Finance"?
