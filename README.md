# LifeOS20

A Claude skill and a small toolkit for turning a messy cloud drive and a notes app into a personal operating system that Claude can run with you.

- **Drive**: numbered life areas (`00 Inbox` to `12 Photos`, `99 Archive`), one naming pattern, and a `CLAUDE.md` rulebook at the root so every Claude session knows the rules.
- **Safe moves**: nothing is overwritten, every move is logged, and any batch can be undone.
- **Intake**: hand Claude a photo, a flyer or a PDF and it files it, creates tasks, and adds renewal dates to a Watch List.
- **Notes app (optional)**: Notion or similar for tasks, projects, people and a Watch List of every expiry and checkup.
- **Desks (optional)**: one Claude project per life area, with paste-ready instructions and a setup-check prompt for each, and a Handoffs list so desks pass work to each other.
- **Rhythm (optional)**: scheduled morning, midday and evening briefs, weekly area briefs, a Friday life review, and desk runs that clear handoffs on their own.
- **Work OS bridge (optional)**: keep employer work in Microsoft 365 Copilot with a ready kit, and pass one headline note each way per week.

It builds on what you already use. No new app, no server, nothing to type every day.

## What is in here

```
skills/life-os-setup/SKILL.md   the skill Claude follows, phase by phase
templates/                      root CLAUDE.md, RULEBOOK.md, MEMORY.md, area files, Watch List spec
templates/desks/                desk instructions: shared block, scope per desk, test prompt
templates/handoffs.md           Handoffs database spec
templates/scheduled-tasks.md    briefs, reviews and desk runs, with a prompt pattern
templates/work-bridge.md        weekly Work to Life and Life to Work notes
docs/life-os-design.md          how desks, handoffs, briefs and the dashboard fit together
work-os-kit/                    Copilot skills for a separate Work OS (setup, daily, bridge)
scripts/                        drivekit (names, mover, skeleton) and command line tools
tests/                          pytest suite for the scripts
```

## Use it with Claude

1. Add the skill: upload the `skills/life-os-setup` folder in Claude's skills settings, or copy it to `~/.claude/skills/` for Claude Code.
2. Give Claude access to your drive folder (Claude desktop app, Claude Code, or a Drive connector).
3. Say: "Set up my Life OS." Claude interviews you briefly, then works phase by phase and asks before anything it cannot undo.
4. For desks, create one Claude project per area, paste its text from `templates/desks/Desk-Instructions.md`, and run its test prompt.

## Use the scripts yourself

Python 3.9 or newer. No dependencies for the core tools. `extract.py` uses `pypdf`, `python-docx`, `openpyxl` and `python-pptx` if installed.

```bash
python scripts/build_skeleton.py "/path/to/My Drive"
python scripts/inventory.py "/path/to/My Drive/Old Stuff" inventory.csv
python scripts/apply_review.py review.csv --log Move-Log.csv --dry-run
python scripts/apply_review.py review.csv --log Move-Log.csv
```

Undo a batch:

```python
from drivekit.mover import undo_batch
undo_batch("review-20261203-101500", log_path="Move-Log.csv")
```

Run the tests:

```bash
pip install pytest
pytest
```

## File naming

`Date_Subject_Detail.ext`

```
2024-04_Whoop_Monthly-Report.pdf
2024-07-18_Child-Name_School-Consent-Form.pdf
2025-10-17_Google-Cloud_Digital-Leader-Certificate.pdf
```

Full rules in `templates/RULEBOOK.md`.

## Safety

- Nothing is deleted without your explicit approval.
- Nothing is overwritten.
- Every move is logged and reversible.
- Folders you mark as protected (a shared family space, live automation) are left alone.

## License

MIT. See `LICENSE`.
