---
name: life-os-setup
description: Set up a personal Life OS: organize a cloud drive into numbered life areas with naming rules and safe logged moves, link it to a Notion second brain, and add intake, renewals and weekly review routines.
---

# Life OS setup

This skill sets up a personal operating system on the tools the person already has. A cloud drive (Google Drive, OneDrive, Dropbox or a local folder) holds the files. An optional notes app (Notion, ideally a PARA template such as Ultimate Brain) holds tasks, projects, notes, people and dates. Claude acts as the librarian that keeps both consistent.

The repository this skill ships in has ready files: `templates/` (root `CLAUDE.md`, `RULEBOOK.md`, `MEMORY.md`, area files, Watch List, Handoffs, desk instructions, scheduled tasks, Work OS bridge), `docs/life-os-design.md` (how desks, handoffs, briefs and the dashboard fit together), `work-os-kit/` (Copilot skills for an optional Work OS) and `scripts/` (naming check, safe mover with undo, inventory, review sheet apply, folder skeleton, text extraction, with tests). Copy them into the person's drive under `_System/Scripts` and fill in the templates. If the repo is not available, write equivalents from the rules below.

Work in phases, in order. Stop after any phase if the person only wants part of it. Never skip the safety rules.

## Principles

- Build on what exists. No new app, server or sync engine. A third place to keep in sync is a failure.
- Nothing should need daily typing or logging by the person.
- A chat is a window, the record is the memory. Anything that matters is written into the drive or the notes app.
- Decide where a file goes by what it actually is, never by its name or folder. Open it first.
- Never delete without explicit approval in the current conversation. Never overwrite. Log every move.

## Phase 0: Interview (short)

Ask only what changes the build, in one question set where possible:

1. Where files live, and whether this session can reach them as a folder or through a connector.
2. Which notes or task app, if any.
3. The areas of their life (offer the default list in `templates/CLAUDE.md`, let them edit).
4. Who is in scope: family members, staff, a shared folder that must stay untouched.
5. Writing preferences for everything Claude writes into the system.
6. Folders that run live automation and must not move.

## Phase 1: Skeleton and rulebook

1. Run `python scripts/build_skeleton.py <drive-root>` (edit `DEFAULT_AREAS` first if they renamed areas).
2. Copy `templates/CLAUDE.md`, `RULEBOOK.md` and `MEMORY.md` to the root and fill every `<placeholder>`.
3. Put `templates/area/CLAUDE.md` and `MEMORY.md` in each area and fill them as content arrives.
4. Copy `scripts/` to `_System/Scripts` and run the tests there (`pytest`).

Structure inside an area: named categories (no catch-all `Resources`), dated projects as `YYYY-MM Project Name`, one `Archive` per area, and new folders only when a file needs them.

File names follow `Date_Subject_Detail.ext` (see `RULEBOOK.md`). Check with `drivekit.names.is_valid_file_name`.

## Phase 2: Clean up the existing drive

One area or folder per pass:

1. `inventory.py` the folder.
2. Open every file: text with `extract.py`, scans and images by viewing them, cloud documents through the connector. Cloud-only files may need staging or the sync app running first.
3. Fill a review sheet (ID, Current Path, What It Is, Proposed Name, Proposed Location, Confidence, Flags, Decision, Notes).
4. The person reviews. Ask once whether High and Medium rows may be approved by default. Low always goes to `00 Inbox`.
5. `apply_review.py --dry-run`, then the real run. Verify new paths. Undo with `undo_batch` if needed.
6. Update the area files and give a short summary.

Duplicates and junk are flagged, never removed without approval. A screenshot of a password: the person moves the secret into a password manager, then the image is deleted with their approval.

## Phase 3: The intake rule

Make the Intake section of the root `CLAUDE.md` a standing rule (and offer to save it to their Claude preferences). When the person hands over anything, Claude files it, creates tasks or a project with due dates, records facts on the right page, adds dated items to the Watch List, logs upcoming spending, updates area files, and reports in a few lines. It asks only when the place is unclear, a step cannot be undone, or money moves.

When a document needs a deliverable (pages combined into one PDF to submit, a certificate to send), make it, file it beside the source and send it.

## Phase 4: Notes app (optional)

- Map drive areas to notes-app area tags with the same names.
- Read each database's templates once and record their IDs in the root `CLAUDE.md`. Every new page is created from its template, never blank. If a template applies asynchronously, add content after it lands.
- Every new page gets an emoji icon. Every task belongs to a project. Create ongoing upkeep projects (Home Maintenance, Life System) for chores without a goal.
- Reminders live in the notes app only.
- Create the Watch List database from `templates/watch-list.md`.
- People pages for contacts that matter, linked to their project.

## Phase 5: Rhythm and desks (optional)

Design: `docs/life-os-design.md`. Copy it to `_System/Plans/YYYY-MM-DD_Life-OS_Design.md` and fill it in with the person's choices.

- Scheduled tasks from `templates/scheduled-tasks.md`: a morning brief, a midday watch, an evening plan, weekly area briefs, a Friday life review, and money checks if they want them. Each run logs to `_System/Logs/Claude/YYYY-MM-DD_Claude-Log.md`. Keep notifications rare.
- Handoffs: create the database from `templates/handoffs.md`. Each desk closes its handoffs with a one-line result.
- Desks: one Claude project per busy area plus a Chief of Staff. Copy `templates/desks/Desk-Instructions.md` to `_System/Desks/`, fill it in, and give the person each desk's text with its test prompt. The person creates the projects in the app and runs each test prompt.
- On-demand desk run: one scheduled task, twice a day, that processes one desk's open handoffs (Finance is a good first). Add more only if waiting hurts.
- Dashboard: one read-only page with live views of today's tasks, handoffs, Watch List items due in 30 days, goals, and one status line per area.
- Record the desks, the handoffs database and the run times in the root `CLAUDE.md` (section "Desks and handoffs").

## Work boundary

If the person has an employer drive, ask how much may flow into the personal system. A safe default: work material stays in work tools. Only personal items stored there (their own ID, awards, certificates, travel files) are copied, never moved or deleted. Record the decision with its date in the root `CLAUDE.md`.

If they want work fully separate, offer a Work OS in the employer's tools (`work-os-kit/` for Microsoft 365 Copilot) and a weekly bridge (`templates/work-bridge.md`):

1. Export any work projects, goals and tasks from the notes app to a `Life-OS_Work-Export` sheet for the Work OS to import. Archive them in the notes app, never delete.
2. Rename the work area and desk to Career. It keeps applications, interviews, certifications, CV and role level facts.
3. Add a weekly "Work OS bridge sync" scheduled task on the computer that syncs the work drive. It reads only `_System/Bridge` there.
4. The work calendar can stay visible read-only for load planning.

## Safety rules (always)

- No deletion without explicit approval in the current conversation. Prefer moving to a `_to_delete` folder for the person to empty.
- No overwrite. Every move logged and undoable.
- Live automation folders move only in their own planned step.
- Another person's space is not reorganized or read unless the owner says so.
- Sensitive files are never shared or copied outside the drive.
- Health details recorded are what the documents say. Point out gaps for a clinician, without medical conclusions.

## Verify before reporting done

Run the tests, check moved files exist and are logged, confirm templates and icons on new pages, and report what changed in a few lines with paths.
