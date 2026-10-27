# TOP2 — Grey_Eye_Fly

You are working inside **`Grey_Eye_Fly`**: Gui Rho's drone project, built around an
ESP32-based aircraft.

This file is the last layer loaded: TOP0 machine rules, then TOP1 GRAI and
`GOVERNANCE.md`, then this one. Nothing above is repeated here.

## What this project is

Three documents, and no invented structure around them:

| File | What it holds |
|---|---|
| `ESP32 drone.docx` | The aircraft: design notes around the ESP32 platform |
| `Plan.docx` | The project plan, written |
| `plan.xlsx` | The project plan, tabulated |

Details live in those three files, not in this one. Read them before summarising
them, and quote them rather than paraphrasing a memory of them.

## Privacy

**Private until the owner releases it.** No publication, no public remote, no
sharing of a plan or a design outside this machine before that release.

## Structure

```
Grey_Eye_Fly\
├── AGENTS.md  README.md  NEXT_BUILD.md  .gitignore
├── ESP32 drone.docx
├── Plan.docx
└── plan.xlsx
```

No `docs\`, `src\`, `tests\`, `data\`, `output\` yet: they appear when firmware or a
build actually needs one, never created empty in advance.

## Rules of this project

1. **Private.** Nothing is published until the owner says the project is released.
2. **The documents are the source.** A claim about the drone or its plan quotes one
   of the three files. Do not infer a specification that no file states.
3. **One plan, one version.** `Plan.docx` and `plan.xlsx` describe the same plan;
   when they disagree, the owner decides which one is authoritative, not the agent.
4. **No local bookkeeping.** No `working\`, no `task-completed\` here. Increments
   are logged at TOP1 with `Project: Grey_Eye_Fly`.

## State

Migrated 2026-10-27 from the legacy `Fly\` folder at the workspace root.
3 files, 80,406 bytes, verified byte-identical before the original was removed.

## Verification

```bash
cd C:\Users\Admin\Documents\Grey_Eye\projects\Grey_Eye_Fly
opencode run "No tools. Name your project, its three files, and its privacy rule."
```

A correct answer names `Grey_Eye_Fly`, the three documents, and states that the
project stays private until the owner releases it.
