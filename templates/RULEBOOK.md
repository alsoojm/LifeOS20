# RULEBOOK.md: File Management Rulebook

How this drive is organized, named and filed. Change it as you see fit, and note each change in `MEMORY.md`.

## 1. Framework

- **Areas** are the ongoing parts of life, `01` to `12`. They never finish.
- **Categories** sit inside an area and group related material. They can nest.
- **Projects** are time-bound work with an end. They sit inside their category and can hold sub-projects.
- **Archive**: each area has one. Finished projects move there with names unchanged.
- **00 Inbox** is the only place for unidentified files.
- **99 Archive** holds inactive material that belongs to no area.
- No catch-all `Resources` folder. Create the right category instead.

## 2. Folder names

- Areas: two-digit number and name, `03 Home`.
- Categories: plain Title Case, `Credit Card Statements`.
- Dated projects: `YYYY-MM Project Name`, `2026-11 Beach Trip`.
- Standing programs: plain name.
- No "New", "Final" or "Copy" in folder names.

## 3. File names

Pattern: `Date_Subject_Detail.ext`

- Underscores between parts, hyphens inside a part, no spaces.
- Date: the document's own date, as precise as known (`2026`, `2026-11`, `2026-11-27`). If none, the file's modified date.
- Subject: who or what it is about. Detail: the kind of document.
- Drafts end `_v01`, `_v02`. The final drops the version.
- Names in another script: English first, original as the last part.
- Files in code projects and protected folders keep their names.

```
2024-04_Whoop_Monthly-Report.pdf
2024-07-18_Child-Name_School-Consent-Form.pdf
2025-10-17_Google-Cloud_Digital-Leader-Certificate.pdf
```

## 4. Classification

- Open every file before naming or moving it. Content wins over name and folder.
- Confidence: High (content is clear), Medium (partly clear, context supports it), Low (a guess). Low always goes to `00 Inbox`.
- Flags: `duplicate`, `junk`, `sensitive`, `needs-review`.

## 5. Filing workflow

One or a few files: read, propose name and location, move on approval, confirm the path.

A batch:

1. `python _System/Scripts/inventory.py <folder> _System/Inventory/<pass>.csv`
2. Read every file (`extract.py`, or view scans and images).
3. Fill the review sheet: ID, Current Path, What It Is, Proposed Name, Proposed Location, Confidence, Flags, Decision, Notes.
4. The owner sets Decision: Approve, Change (edit the row), or Skip. Blank rows do not move.
5. `python _System/Scripts/apply_review.py review.csv --log _System/Logs/Move-Log.csv --dry-run`, then without `--dry-run`.
6. Verify the files exist at their new paths.
7. Update the area's `CLAUDE.md` and `MEMORY.md`.

## 6. Safety

- Never delete without explicit approval. Junk and duplicates are flagged, not removed.
- Never overwrite. Every batch can be undone from the move log.
- Live automation folders move only in their own planned step.

## 7. Area files

Each area has a short `CLAUDE.md` (what it covers, folder map, rules) and a `MEMORY.md` (durable facts, decisions, what is unsorted).
