# Life OS: design

How the pieces fit once the drive is organized: desks, handoffs, briefs, a dashboard and, optionally, a bridge to a separate Work OS. The setup skill builds this in Phase 5.

## 1. Why

A life that runs through a cloud drive, a notes app and Claude still has three problems:

- Chats mix unrelated topics.
- What is said in one chat is lost to the next.
- Data (health, money, documents, goals) sits there without turning into advice, actions or timely nudges.

The answer is to build on what already exists, not a new app.

## 2. Goals, non-goals, anti-goals

Goals
- Each busy area has its own desk that knows the area's rules and state.
- Nothing has to be re-explained between chats.
- Each area gets a weekly verdict with at most three actions.
- One read-only page shows today, every area and what is due.

Non-goals
- A new app, database server or sync engine.
- Replacing the drive or the notes app as sources of truth.
- Real-time health data. A weekly export is enough until a sync is worth paying for.

Anti-goals (a failure even if it works)
- Anything that needs daily typing or logging by the person. Daily expense logs and journal-style system logs die this way.
- A third place to keep in sync.
- More notifications. Desks never message the person. The scheduled briefs are the only voice.

## 3. Approaches considered

1. **Desks on the existing system (chosen).** Claude projects per area, a handoff log, weekly area briefs and a dashboard page, all on the drive and the notes app. Little to maintain. The look is whatever Claude and the notes app offer.
2. **A chat bot as the front door (dropped).** One messaging topic per area. Phone first, but tied to a home computer being awake and weak for heavy work. Claude scheduled tasks replace its jobs.
3. **A custom Life OS app (deferred).** Full control, but a third source of truth and ongoing upkeep. Revisit after a month of option 1, using its gaps as the spec.

## 4. The design

### 4.1 Desks

One Claude project per area the person works in, named like the drive area and the notes-app tag. A Chief of Staff desk covers planning, cross-area questions and the Life OS itself. Inbox, Photos and Archive get no desk. Setup text, scope blocks and a test prompt: `templates/desks/Desk-Instructions.md`.

Something that touches two areas is worked in the desk it mostly belongs to and handed off to the other.

### 4.2 Continuity: handoffs

A chat is a window, the record is the memory.

- Area state and decisions: the area `MEMORY.md`.
- Work to do: tasks in the notes app.
- Anything one desk or run needs another desk to know or do: a row in the Handoffs database (`templates/handoffs.md`).

### 4.3 On-demand desk runs

A desk can have its own scheduled run that processes its handoffs without the person opening it. Start with one (Finance is a good first) to save usage. Add more only if waiting hurts. Chats cannot start a scheduled task, so "send this to Finance" writes the handoff and the next run, or a tap on "Run now", handles it.

### 4.4 Weekly area briefs

One run on Thursday night, no notification, one note per busy area: a status line, at most three actions created as tasks, one question only if it unblocks something. The Friday life review reads them and names any clash between areas. Running all briefs in one task saves usage.

### 4.5 Life dashboard

One page in the notes app, pinned, read-only for the person: today's tasks, one line per area, Watch List items due in 30 days, goals, a two-line money summary, open handoffs. Live parts are linked views, so they never need refreshing. The Areas and Money lines are rewritten by the Friday review.

### 4.6 Work OS and the bridge (optional)

If the employer's work should not live in a personal system, it moves to a Work OS inside the employer's tools (`work-os-kit/` has one for Microsoft 365 Copilot). The work desk becomes a Career desk that keeps only the person's career: applications, interviews, certifications, CV, role level facts. A weekly bridge carries headlines both ways (`templates/work-bridge.md`). The work calendar can stay visible read-only for load planning.

## 5. Build order

1. Handoffs database and the dashboard page.
2. Desk instructions. The person creates the projects and runs each test prompt.
3. One on-demand desk run.
4. Weekly area briefs.
5. Morning brief and Friday review updated to read handoffs and briefs.
6. Work OS and bridge, if wanted.
7. After a month: review the gaps. Real ones become the spec for anything custom.

## 6. Writing it down

Keep the person's filled-in version of this design in `_System/Plans/YYYY-MM-DD_Life-OS_Design.md`. Every later change gets a dated section at the end and a dated line in the root `MEMORY.md`.
