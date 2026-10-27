# Flying Data Simulator — Liftoff: Micro Drones telemetry pipeline

End-to-end data pipeline on Windows for **Liftoff: Micro Drones**: low-level UDP
socket reading → batched relational SQLite storage → metadata linking → automated
session linking → analytics views. Python stdlib only.

**Project:** Grey_Eye_Fly (private until released). Lives inside the Grey_Eye_Fly
project folder, alongside the aircraft design documents.

```
   [ Liftoff: Micro Drones ]
     /                    \
(Real-Time UDP)      (XML / Player.log)
      |                       |
  M1: Socket Listener     M2: Metadata Parser
      \                       /
       v                     v
    M1: SQLite Storage        |
       [ drones ] [ tracks ]  |
       [ flight_sessions ]    |
                |             |
                v (FK)        |
         [ telemetry_frames ] |
                |             |
          M3: Pipeline + Views
```

## Milestones

| Milestone | Step(s) | Files | Status |
|---|---|---|---|
| **M1** — Acquire and store telemetry effectively | 1, 2, 4 | `telemetry_receiver.py`, `schema_manager.py`, `telemetry_storage_worker.py` | DONE |
| **M2** — Metadata acquisition | 3 | `metadata_extractor.py` | DONE |
| **M3** — Automated linking + pipeline + analytics | 5 | `main_pipeline.py`, `schema_manager.py` (`v_flight_telemetry_complete` view) | DONE |

## Packet format (97 bytes, little-endian IEEE 754)

| Field | Format | Offset |
|---|---|---|
| Timestamp | 1f | 0 |
| Position (x,y,z) | 3f | 4 |
| Attitude (x,y,z,w) | 4f | 16 |
| Velocity (x,y,z) | 3f | 32 |
| Gyro (x,y,z) | 3f | 44 |
| Input (throttle,roll,pitch,yaw) | 4f | 56 |
| Battery (volts,pct) | 2f | 72 |
| Motor count | 1B | 80 |
| Motor RPM (lf,rf,lb,rb) | 4f | 81 |

`PACKET_FORMAT = "<1f3f4f3f3f4f2f1B4f"`, `PACKET_SIZE = 97` bytes.

## SQLite schema

`drones`, `tracks`, `flight_sessions`, `telemetry_frames` (26 columns) +
index `idx_session_time(session_id, timestamp)`, WAL journal mode,
`synchronous = NORMAL`.

## Session linking

When the in-game timestamp jumps backwards (`last_timestamp - frame["timestamp"] >
1.0`, indicating the user pressed **`R`** to reset), a new `flight_sessions` row
is created and all subsequent UDP frames are tagged with the new `session_id`.

## Files

| File | Purpose |
|---|---|
| `telemetry_receiver.py` | UDP socket bind + `parse_packet()` (97-byte unpack) |
| `schema_manager.py` | `init_database()`, `create_views()` (`v_flight_telemetry_complete`) |
| `telemetry_storage_worker.py` | `TelemetryWriter` thread: Queue + batched flush + drain-on-stop |
| `metadata_extractor.py` | `parse_drone_spec()`, `parse_track_info()`, `detect_runtime_state()` |
| `main_pipeline.py` | Unified pipeline: metadata → session → ingestion → reset linking → shutdown |

## In-game configuration

Create or modify
`%USERPROFILE%\AppData\LocalLow\LuGus Studios\Liftoff: Micro Drones\
TelemetryConfiguration.json`:

```json
{
  "EndPoint": "127.0.0.1:9001",
  "StreamFormat": [
    "Timestamp", "Position", "Attitude", "Velocity",
    "Gyro", "Input", "Battery", "MotorRPM"
  ]
}
```

Pressing **`R`** (Reset Drone) in-game causes Liftoff to re-read this file
immediately.

## Analytics view

`v_flight_telemetry_complete` joins sessions, drones, tracks, and telemetry
frames. Example query (avg/max speed per session):

```sql
SELECT
    drone_name,
    environment_name,
    flight_type,
    AVG(SQRT(vel_x*vel_x + vel_y*vel_y + vel_z*vel_z)) AS avg_speed_mps,
    MAX(SQRT(vel_x*vel_x + vel_y*vel_y + vel_z*vel_z)) AS max_speed_mps
FROM v_flight_telemetry_complete
GROUP BY session_id;
```

## Notes / changes from the draft

- `main_pipeline.py` now calls `parse_drone_spec()` and `parse_track_info()`
  from `metadata_extractor.py` instead of hardcoding drone/track data
  (draft Step 5 hardcoded `drone_data`/`track_data`).
- The `v_flight_telemetry_complete` view is created by
  `schema_manager.create_views()`, not as a standalone SQL snippet.
- All Python files live at the project root of `Grey_Eye_Fly`; no `src\`,
  `tests\`, `data\`, or `output\` folders were created in advance.

## Queue

See `NEXT_BUILD.md` for the increment-level queue (M1–M3, all DONE).
Increments are logged at TOP1 (`task-completed\`) with `Project: Grey_Eye_Fly`.
