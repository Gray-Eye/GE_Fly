# TOP2 — GE_Fly

You are working inside **`GE_Fly`**: Gui Rho's drone project. It has two branches,
and they do not depend on each other: the **Liftoff simulator pipeline**, built and
working, and the **real aircraft**, not started.

This file is the last layer loaded: TOP0 machine rules, then TOP1 GRAI and
`GOVERNANCE.md`, then this one. Nothing above is repeated here.

## What this project is

| Branch | Folder | State |
|---|---|---|
| Simulator telemetry — Liftoff: Micro Drones | `liftoff\` | M1–M3 complete 2026-11-06 |
| Real aircraft | `mecha\` | empty; the owner's plan note only |

## Structure

```
GE_Fly\
├── AGENTS.md  README.md  NEXT_BUILD.md  .gitignore
├── liftoff\
│   ├── draft\      # the M1–M3 pipeline and its specification
│   ├── dev\        # acquisition scripts and raw captures
│   ├── valid\      # validated captures
│   ├── data\       # stored captures
│   ├── TelemetryConfiguration.json
│   └── guide_data.txt
└── mecha\
    └── grey_eye_fly.md   # the owner's plan note, 2026-11-25
```

The four stage folders keep their historical names. `draft\` holds the pipeline
itself, not a draft of it; `dev`, `valid` and `data` hold the captures of each
stage, as the owner named them.

## The pipeline — `liftoff\draft\`

| File | What it holds |
|---|---|
| `flying_data_simulator.md` | The guideline: UDP socket → SQLite storage → metadata linking → automated session linking → analytics views |
| `telemetry_receiver.py` | UDP socket bind + 97-byte packet parser |
| `schema_manager.py` | Normalized SQLite schema + `v_flight_telemetry_complete` view |
| `telemetry_storage_worker.py` | Thread-safe Queue writer: batched flush + drain-on-stop |
| `metadata_extractor.py` | `.drone` XML, `.track`/`.race` XML, `Player.log` parsers |
| `main_pipeline.py` | Unified pipeline wiring M1–M3 together |
| `guide for AI agent task..txt` | The owner's instruction for the build |

`liftoff\dev\` also holds three acquisition scripts — `liftoff_telemetry.py`,
`liftoff_telemetry_csv_10hz.py`, `liftoff_telemetry_sqlite.py` — which write the
captures. They are the front end; the pipeline is the back end.

## Privacy

**Private until released.** No publication, no public remote, no sharing of a
plan, a design or a capture outside this machine before release.

## Rules of this project

1. **Private.** Nothing is published until the owner says the project is released.
2. **The documents are the source.** A claim about the pipeline quotes
   `liftoff\draft\flying_data_simulator.md`. Do not infer a specification that no
   file states.
3. **One plan, one version.** `NEXT_BUILD.md` describes the queue; when it
   disagrees with `flying_data_simulator.md`, the owner decides, not the agent.
4. **No local bookkeeping.** No `task\` folder here. Increments are logged at TOP1
   in `task\working\` and `task\task-completed\`, with `Project: GE_Fly`.
5. **The simulator does not bind the aircraft.** `mecha\` stays empty until the
   owner names a direction; nothing is scaffolded in advance.

## State

| Item | State |
|---|---|
| Migrated | 2026-10-27 from the legacy `Fly\` folder |
| Renamed | 2026-11-26 — `Grey_Eye_Fly` → `GE_Fly`, simulator moved under `liftoff\`, `mecha\` created (ADR-005) |
| Pipeline | M1–M3 complete 2026-11-06 |
| Originals | `ESP32 drone.docx`, `Plan.docx`, `plan.xlsx` and the old admin files left the disk on 2026-11-26; they remain in the repository at commit `bb4ecc8` |
| Next | none queued — the owner sets the direction |
