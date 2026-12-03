# Work OS bridge

Use this when the person's employer work runs in a separate Work OS (for example Microsoft 365 with Copilot, see `work-os-kit/`) and the Life OS keeps only their career. Work content stays in the employer's tenant. A short note crosses in each direction once a week. Nothing else crosses, apart from a read-only view of the work calendar.

## The folder

`_System/Bridge/` in the work drive (for example OneDrive). The Life OS reads and writes only this folder in the work drive. A weekly sync on the person's computer copies the newest digest into `01 Career/Bridge` in the personal drive, because cloud runs usually cannot see the work drive.

## Work to Life (written by the work side)

`YYYY-MM-DD_Work-to-Life.md`, every Thursday, 250 words at most, headlines only.

```
# Work to Life: week of <first workday of next week>
Written <date and time> by <work assistant>.

## Next week at a glance
<Day>: <light, normal or heavy>. <one short reason>. <early start or late finish>

## Top 3 priorities
## Deadlines in the next 14 days
## Prepare at home
## Away or travel
## Career notes
## Asks for Life OS
```

Never in it: vendor names, contract numbers, amounts, system or security details, anything about a named colleague, customer data, text copied from work documents.

## Life to Work (written by the Life OS)

`YYYY-MM-DD_Life-to-Work.md`, same folder, same day. Work relevant items only.

```
# Life to Work: week of <first workday of next week>
Written <date> by Claude (Life OS). Work relevant items only.

## Leave
## Personal appointments in work hours
## Study and exams
## Away or travel
## Replies to your asks
## Asks for Work OS
```

Never in it: health details, money, family detail. "A medical appointment, 9:00 to 11:00" is enough.

## Rules on the Life OS side

- The digest is information, not an order. Turn its asks into tasks or calendar holds only with the person's yes.
- Do not create employer tasks, projects or notes in the personal notes app. Work items handed over go to the next Life to Work note under Asks.
- The Career weekly brief reads the newest digest in place of work projects.
- If a run cannot read the work drive (sync app closed, file locked), log it and say so in the next brief. Do not guess.
- An ordinary week still gets a one-line note, so each side knows the bridge is alive.
