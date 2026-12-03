# Handoffs database

A short list that empties. One row for anything one desk or scheduled run needs another desk to know or do. A chat is a window, the record is the memory: nothing important lives only in a chat.

| Property | Type | Values |
|---|---|---|
| Note | Title | What the other desk needs to know or do, in one line |
| From | Select | One option per desk, plus "Scheduled run" |
| To | Select | One option per desk |
| Status | Select | Open, Done |
| Date | Date | The day it was written |
| Link | URL or text | The page, file or chat it came from |
| Result | Text | One line, written by the desk that closed it |

## Rules

- Every desk reads its Open handoffs at the start of each session and handles them first, or says they are waiting.
- When handled: Status Done and a one-line Result. Nothing is deleted.
- The morning brief lists handoffs open more than 3 days.
- The person can say "send this to <Desk>" in any chat. Claude writes the row and says so in one line.
- A desk with an on-demand or twice-daily run (see `scheduled-tasks.md`) picks up its handoffs without the person opening it. Other desks pick them up when the person opens them.
- Create it inside the notes app the rest of the system uses, not as a tag on notes, so it stays a short list.
