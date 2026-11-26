# GE_Fly

Gui Rho's drone project. Two branches that do not depend on each other.

| Branch | Folder | State |
|---|---|---|
| Liftoff: Micro Drones — telemetry pipeline | `liftoff\` | working, M1–M3 done 2026-11-06 |
| Real aircraft | `mecha\` | empty, direction not set |

## What the pipeline does

A UDP listener captures the simulator's 97-byte telemetry packets, stores them in
a normalized SQLite database through a batched queue, links each capture to its
drone and track metadata, splits sessions on a timestamp jump, and exposes a
`v_flight_telemetry_complete` view for analysis.

## Tree

```
GE_Fly\
├── AGENTS.md      identity, scope, rules
├── NEXT_BUILD.md  queue
├── liftoff\
│   ├── draft\     the pipeline: specification + five modules
│   ├── dev\       acquisition scripts + raw captures
│   ├── valid\     validated captures
│   ├── data\      stored captures
│   └── TelemetryConfiguration.json, guide_data.txt
└── mecha\         the real aircraft — owner's plan note only
```

## Run it

```bash
cd C:\Users\Admin\Documents\Grey_Eye\projects\GE_Fly\liftoff\draft
python main_pipeline.py
```

The simulator must be running for the socket to receive anything. Stop with
Ctrl+C: the writer drains its queue before exiting.

## Where a file goes

| Kind | Folder |
|---|---|
| Pipeline code and its specification | `liftoff\draft\` |
| Acquisition scripts, raw captures | `liftoff\dev\` |
| Validated captures | `liftoff\valid\` |
| Stored captures, database | `liftoff\data\` |
| Aircraft work | `mecha\` |
| Notes about an increment | TOP1 `task\working\` |

## Verify

The pipeline is proven by running it against a live simulator and querying the
view. There is no test suite yet; `NEXT_BUILD.md` records what is done.
