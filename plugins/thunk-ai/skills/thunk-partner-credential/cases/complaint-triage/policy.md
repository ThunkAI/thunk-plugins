# Cedar Ridge Bank: complaint triage policy

## 1. Category

Give every complaint exactly one category, by what the complaint is about:

| Category | The complaint is about |
| --- | --- |
| `Fraud` | A transaction the customer did not make or authorize, or money taken through a scam (including someone pretending to be the bank) |
| `Fees` | A fee, charge or interest the bank applied (overdraft, maintenance, late fees) |
| `Payments` | A payment, transfer, wire, deposit or check that was late, held, lost or duplicated, where the customer made or authorized it |
| `AccountAccess` | The customer cannot get into their account or move their money: locked out of online banking, an account frozen or blocked |
| `Lending` | A loan, mortgage or credit card application or decision, or how a loan payment was applied |
| `Service` | How the customer was treated: waiting times, rudeness, requests not answered |

## 2. Regulatory complaint

A complaint is regulatory (`isRegulatory` = Yes) when **any** of these is true:

- its category is `Fraud`;
- it alleges discrimination (being treated differently because of race, ethnicity, age, sex,
  religion, disability or another personal characteristic);
- it mentions a regulator, an ombudsman, an attorney or a lawyer;
- it disputes a credit decision: a loan, mortgage or credit application that was declined.

Otherwise it is not regulatory.

## 3. Severity

The amount is the money the customer says they lost, were charged or have waiting, in US dollars.
A complaint that names no amount has an amount of zero.

| Severity | When (the first row that applies) |
| --- | --- |
| `High` | The complaint is regulatory; or the amount is $1,000 or more; or the customer is vulnerable: aged 75 or older, recently bereaved, or seriously ill |
| `Medium` | The amount is $100 or more; or the category is `AccountAccess` |
| `Low` | Anything else |

## 4. Response due

| Severity | `responseDueDays` |
| --- | --- |
| High | 2 |
| Medium | 5 |
| Low | 10 |

## 5. Review

A complaints officer reviews the triage of every High complaint before anyone replies to the
customer.
