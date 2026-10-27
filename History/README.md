# Grey_Eye_Fly

Gui Rho's drone project, built around an ESP32-based aircraft.

**Private until released.**

## State

| Item | State |
|---|---|
| Migration | done 2026-10-27, from the legacy `Fly\` folder |
| Content | 3 files, 80,406 bytes, verified byte-identical |
| Queue | empty — no increment named yet |

## Tree

```
Grey_Eye_Fly\
├── AGENTS.md            # identity, privacy, rules
├── NEXT_BUILD.md        # queue
├── README.md            # this file
├── .gitignore
├── ESP32 drone.docx     # the aircraft: design notes
├── Plan.docx            # the plan, written
└── plan.xlsx            # the plan, tabulated
```

Three documents, migrated as they were. Nothing renamed, nothing reorganised.

## Entry points

| You want to | Start here |
|---|---|
| Know the rules and the privacy boundary | `AGENTS.md` |
| Know what is queued | `NEXT_BUILD.md` |
| Work on the aircraft | `ESP32 drone.docx` |
| Work on the plan | `Plan.docx` and `plan.xlsx` |

## Why there is no `docs\`, `src\`, `tests\`, `data\`, `output\`

Nothing in this project has needed one yet. The day firmware appears, `src\` and
`tests\` appear with it — not before.

## Verify

```bash
cd C:\Users\Admin\Documents\Grey_Eye\projects\Grey_Eye_Fly
opencode run "No tools. Name your project, its three files, and its privacy rule."
```
