# Larkspur Health: leave policy

## Working days

A request covers every date from its first day to its last day, both included. Its **working
days** are the dates in that range that are Monday to Friday and not a company holiday.

Company holidays in 2027:

| Date | Holiday |
| --- | --- |
| Friday 1 January | New Year's Day |
| Monday 18 January | Martin Luther King Jr. Day |
| Monday 15 February | Presidents' Day |
| Monday 31 May | Memorial Day |
| Friday 18 June | Juneteenth (observed) |
| Monday 5 July | Independence Day (observed) |
| Monday 6 September | Labor Day |
| Thursday 25 November | Thanksgiving |
| Friday 26 November | Day after Thanksgiving |
| Friday 24 December | Christmas Day (observed) |
| Friday 31 December | New Year's Day 2028 (observed) |

**Notice** is the number of calendar days from the date the request was sent to the first day
of leave.

## Decisions

Apply the rules in order. The first rule that applies decides the request.

1. **Unknown employee.** If the employee ID is not on the roster, the decision is `NeedsHR`.
2. The rest depend on the type of leave.
3. **Vacation.**
   a. If the working days are more than the employee's vacation balance: `Deny`.
   b. Otherwise, if the notice is less than 14 days: `NeedsManager`.
   c. Otherwise, if the employee's role is Clinical and the working days are more than 10:
      `NeedsManager` (clinic staffing).
   d. Otherwise: `Approve`.
4. **Sick leave.**
   a. If the working days are more than the employee's sick balance: `NeedsHR`.
   b. Otherwise, if the working days are more than 3 and the request does not say a doctor's
      note is attached: `NeedsHR`.
   c. Otherwise: `Approve`. (Sick leave may start before the request was sent.)
5. **Bereavement leave.** Up to 5 working days: `Approve`. More than 5: `NeedsManager`.
6. **Parental leave.** If the first day of leave is before the employee's first anniversary of
   their hire date: `Deny`. Otherwise: `NeedsHR` (HR arranges parental leave with the employee).
7. **Unpaid leave.** Always `NeedsManager`.

The reason should name the rule and give the figures: the working days, the balance, the notice
or the anniversary date.
