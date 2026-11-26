# GE_Fly — Project Queue
# Updated: 2026-11-26
# One increment at a time. Stop for the owner's validation.

## Focus

`liftoff\draft\flying_data_simulator.md` — end-to-end telemetry data pipeline on
Windows for **Liftoff: Micro Drones**: UDP socket listener → batched SQLite storage
→ metadata linking → automated session linking → analytics views.

Private until released. No publication, no public remote, no sharing outside this
machine before release.

## Layout since 2026-11-26

`Grey_Eye_Fly` → `GE_Fly`; the simulator work moved under `liftoff\` (`draft`,
`dev`, `valid`, `data`); `mecha\` was created for the real aircraft. ADR-005.

## Milestones

M1 — Acquire and store telemetry effectively   (Steps 1, 2, 4 of the guideline)  DONE  2026-11-06
  M1.1  telemetry_receiver.py — UDP socket + 97-byte packet parser        DONE  2026-11-06
  M1.2  schema_manager.py — normalized SQLite schema + WAL + index        DONE  2026-11-06
  M1.3  telemetry_storage_worker.py — Queue + batched flush + drain       DONE  2026-11-06

M2 — Metadata acquisition                                                (Step 3)  DONE  2026-11-06
  M2.1  metadata_extractor.py — .drone XML, .track/.race XML, Player.log  DONE  2026-11-06

M3 — Automated linking + pipeline + analytics                            (Step 5)
  M3.1  main_pipeline.py — wire M1+M2, session reset linking              DONE  2026-11-06
  M3.2  v_flight_telemetry_complete view + analytics query                DONE  2026-11-06

## Queued

Nothing. The pipeline is complete and the aircraft has no direction yet; both are
the owner's to set.

## Rules in force

- Private until released (AGENTS.md rule 1).
- No local bookkeeping: no `task\` folder in this project. Increments are logged
  at TOP1 with `Project: GE_Fly`.
- No empty folders invented in advance.
- Python stdlib only.
