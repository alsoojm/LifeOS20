# Work OS kit for Microsoft 365 Copilot

Three skills that set up and run a Work OS inside an employer's Microsoft 365 tenant, as the twin of the personal Life OS. Use it when work content should stay in work tools and only weekly headlines should reach the personal system.

| Skill | What it does | When |
|---|---|---|
| `work-os-setup` | Builds the folders, the Register workbook, the Planner plan, the desks, the scheduled tasks and the bridge, one approved step at a time | Once, then again if a piece is missing |
| `work-os` | Intake, morning brief, weekly review, monthly watch list check, handoffs | Every day |
| `life-os-bridge` | Writes the weekly headline digest for Life OS and reads the note coming back | Once a week |

Before installing, replace the placeholders in each file: `<Name>`, `<Employer>`, `<role>`, `<work week>`, `<time zone>`, and the desk list in `work-os-setup/references/rulebook.md`.

## Install

Skills need a Microsoft 365 Copilot license with Agents and Skills enabled. Pick one of the two ways.

**A. Copilot Cowork (best fit, it can create and edit files).** Copy the three skill folders into your OneDrive at `Documents/Cowork/skills/`. Each folder keeps its name and its `SKILL.md`. Or upload each folder as a zip from the Cowork skills page.

**B. Copilot Chat.** Open Copilot, go to Agents, choose Add, then Upload skill, and upload each `SKILL.md`. Zip `work-os-setup` with its `references/` folder so the rulebook goes with it.

If skills are switched off in the tenant, paste a `SKILL.md` into a chat as the first message and say "follow this".

## Run

1. Start a new chat and type: `Run the work-os-setup skill.`
2. It begins with a capability check, then goes step by step and waits for a yes at each one.
3. At step 6 it asks for an export of work items from the Life OS, if there are any to move.
4. When setup is done, the scheduled tasks call `work-os` and `life-os-bridge` on their own.

## What crosses between the two systems

- Work to Life: one short digest a week in `_System/Bridge/`, headlines only. The strict list of what may and may not go in is inside `life-os-bridge`.
- Life to Work: one short note a week in the same folder with leave, appointments, travel and study dates.
- The calendar, read-only.
- Nothing else. The Life OS side of the bridge is in `templates/work-bridge.md`.

## Check before the first run

- Is Cowork enabled, and which models has the tenant allowed?
- Can Copilot create a Planner plan and folders? Step 0 answers this.
- Which sensitivity label should the Register and the bridge digest carry?
