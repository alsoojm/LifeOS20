# Watch List database

One row for every date that matters: document expiries, renewals, checkups, vaccinations, contracts and subscriptions. A daily or weekly scheduled check warns ahead of time.

| Property | Type | Values |
|---|---|---|
| Item | Title | "Passport (Jane)", "Car registration" |
| Category | Select | ID and passport, Residence permit, Car, Insurance, Health checkup, Vaccination, Contract, Subscription, Other |
| Person | Select | One option per family member, plus Family, Car, Home |
| Status | Select | OK, Check, Renewing, Done |
| Due | Date | Expiry or due date |
| Document | Text | Drive path of the source document |
| How to renew | Text | Where and how |
| Notes | Text | What the document says, gaps to confirm |
| Repeats every (months) | Number | For recurring items. When done, move Due forward by this many months |
| Warn days before | Number | First warning, then again at 30 and 7 days |
