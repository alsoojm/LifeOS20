# Scheduled tasks

The rhythm that runs the Life OS without daily typing. Create these with the session's scheduling tools and fill in the times. Odd minutes (7:17, 12:53) spread load away from the top of the hour.

Rules for every run:

- Push notifications off unless the run exists to alert. Desks never message the person. The briefs are the only voice.
- Each run appends to `_System/Logs/Claude/YYYY-MM-DD_Claude-Log.md`: what it read, what it changed, what it could not do.
- Each run reads the root `CLAUDE.md` first and follows its rules.
- A run that needs a local folder (not a cloud connector) needs that computer awake with the Claude desktop app open. Say so in its prompt.

## Daily

| Task | When (example) | What it does |
|---|---|---|
| Morning brief | Workdays 5:15, weekends 7:17 | Today's calendar, tasks due and overdue, Watch List items inside their warning window, handoffs open more than 3 days, anything from the newest Work to Life digest that touches today. One screen. |
| Midday watch | 12:47 | Only what changed since the morning: new urgent items, a clash, a missed deadline. Silent if nothing. |
| Evening plan | 20:04 | Tomorrow's load, what to prepare tonight, at most three tasks to move. |
| Desk: process handoffs | 12:53 and 19:53 | One per desk that needs it (start with Finance). Handles Open handoffs with To = that desk, marks each Done with a one-line Result. Also runs on "Run now". |

## Weekly

| Task | When (example) | What it does |
|---|---|---|
| Weekly area briefs | Thursday night | One note per busy area (for example Career, Home, Family, Health), Type Brief, titled "<Area> brief: week of <date>": one status line, at most three actions created as tasks (checked first so none duplicate), one question only if it unblocks something. |
| Work OS bridge sync | Thursday evening, after the work side writes its digest | Only if there is a Work OS. Copies the newest Work to Life digest into `01 Career/Bridge` and writes the Life to Work note back. See `work-bridge.md`. Needs the computer that syncs the work drive. |
| Weekly life review | Friday morning | Reads the area briefs, the money check and the Watch List. Names any clash between areas. At most three actions per area. Rewrites the Areas and Money lines on the dashboard. |
| Weekly money check | Friday | Statements and spending against the budget. Two-line summary for the dashboard. |

## Monthly

| Task | When (example) | What it does |
|---|---|---|
| Monthly money review | 3rd of the month | Last month against the plan, what to change. |
| Payday reminder | Around payday | Transfers and bills to schedule. |

## Prompt pattern

```
Scheduled run: <Task name>. Read "<Drive root>/CLAUDE.md" and follow it.
<What to read, what to write, where.>
Log what you did to "_System/Logs/Claude/<today>_Claude-Log.md".
Keep it short. Do not message me unless <condition>.
```

Chats cannot start a scheduled task. A desk that says "send this to Finance" writes the handoff, and the next Finance run (or "Run now") picks it up.
