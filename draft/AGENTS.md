# TOP2 — Grey_Eye_Fly

You are working inside **`Grey_Eye_Fly`**: Gui Rho's drone project, built around an
ESP32-based aircraft. The project now also carries the Liftoff: Micro Drones
telemetry data pipeline defined in `flying_data_simulator.md`.

This file is the last layer loaded: TOP0 machine rules, then TOP1 GRAI and
`GOVERNANCE.md`, then this one. Nothing above is repeated here.

## What this project is

| File | What it holds |
|---|---|
| `flying_data_simulator.md` | Telemetry data pipeline guideline (Liftoff: Micro Drones): UDP socket → SQLite storage → metadata linking → automated session linking → analytics views |
| `telemetry_receiver.py` | UDP socket bind + 97-byte packet parser |
| `schema_manager.py` | Normalized SQLite schema + `v_flight_telemetry_complete` view |
| `telemetry_storage_worker.py` | Thread-safe Queue writer: batched flush + drain-on-stop |
| `metadata_extractor.py` | `.drone` XML, `.track`/`.race` XML, `Player.log` parsers |
| `main_pipeline.py` | Unified pipeline wiring M1–M3 together |
| `NEXT_BUILD.md` | Increment queue (milestones M1–M3) |

The original migrated documents — `ESP32 drone.docx`, `Plan.docx`, `plan.xlsx` —
were moved to `History\` (they were starter placeholders, content not current).
They are archived there, not deleted.

## Privacy

**Private until released.** No publication, no public remote, no sharing of a
plan or a design outside this machine before release.

## Structure

```
Grey_Eye_Fly\
├── AGENTS.md  README.md  NEXT_BUILD.md  .gitignore
├── flying_data_simulator.md
├── telemetry_receiver.py
├── telemetry_storage_worker.py
├── schema_manager.py
├── metadata_extractor.py
├── main_pipeline.py
└── History\       # archived originals (ESP32 drone.docx, Plan.docx, plan.xlsx, AGENTS.md, README.md, NEXT_BUILD.md)
```

No `docs\`, `src\`, `tests\`, `data\`, `output\` created empty in advance: they
appear when a build actually needs one, never before.

## Rules of this project

1. **Private.** Nothing is published until the owner says the project is released.
2. **The documents are the source.** A claim about the telemetry pipeline quotes
   `flying_data_simulator.md`. Do not infer a specification that no file states.
3. **One plan, one version.** `NEXT_BUILD.md` describes the queue; when it
   disagrees with `flying_data_simulator.md`, the owner decides, not the agent.
4. **No local bookkeeping.** No `working\`, no `task-completed\` here. Increments
   are logged at TOP1 with `Project: Grey_Eye_Fly`.

## State

Migrated 2026-10-27 from the legacy `Fly\` folder at the workspace root.
Milestones M1–M3 of `flying_data_simulator.md` complete 2026-11-06.
