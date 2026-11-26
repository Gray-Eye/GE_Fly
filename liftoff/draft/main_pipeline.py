"""Unified telemetry pipeline for Liftoff: Micro Drones.

Wires together:
  - telemetry_receiver:  UDP socket + packet parser
  - telemetry_storage_worker: batched Queue writer to SQLite
  - metadata_extractor:  .drone spec, .track/.race info, Player.log state
  - schema_manager:      normalized SQLite schema

Session linking: when the in-game timestamp jumps backwards (user pressed 'R'
to reset the drone), a new flight_sessions row is created and subsequent UDP
frames are tagged with the new session_id.
"""

import queue
import sqlite3
import time

from schema_manager import init_database, DB_PATH
from telemetry_receiver import init_socket, parse_packet
from telemetry_storage_worker import TelemetryWriter
from metadata_extractor import parse_drone_spec, parse_track_info, detect_runtime_state


def get_or_create_metadata(conn, drone_file_path, track_file_path, flight_type):
    """Insert-or-ignore drone/track, create a flight session, return session_id."""
    cur = conn.cursor()

    drone_spec = parse_drone_spec(drone_file_path)
    track_info = parse_track_info(track_file_path)

    # Insert or fetch Drone
    cur.execute("""
        INSERT OR IGNORE INTO drones (name, weight_grams, motor_kv, battery_cells, battery_mah, prop_diameter, camera_tilt_deg)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (drone_spec["drone_name"], drone_spec["weight_grams"], drone_spec["motor_kv"],
          drone_spec["battery_cells"], drone_spec["battery_mah"], drone_spec["prop_diameter"], drone_spec["camera_tilt_deg"]))
    cur.execute("SELECT drone_id FROM drones WHERE name = ?", (drone_spec["drone_name"],))
    drone_id = cur.fetchone()[0]

    # Insert or fetch Track
    cur.execute("""
        INSERT OR IGNORE INTO tracks (track_name, environment_name, gate_count, lap_count)
        VALUES (?, ?, ?, ?)
    """, (track_info["track_name"], track_info["environment_name"], track_info["gate_count"], track_info["lap_count"]))
    cur.execute("SELECT track_id FROM tracks WHERE track_name = ? AND environment_name = ?",
                (track_info["track_name"], track_info["environment_name"]))
    track_id = cur.fetchone()[0]

    # Create new Flight Session
    cur.execute("""
        INSERT INTO flight_sessions (flight_type, drone_id, track_id)
        VALUES (?, ?, ?)
    """, (flight_type, drone_id, track_id))
    conn.commit()
    return cur.lastrowid


def main(drone_file_path=None, track_file_path=None, ip="127.0.0.1", port=9001):
    init_database(DB_PATH)
    meta_conn = sqlite3.connect(DB_PATH)

    env_name, detected_mode = detect_runtime_state()
    current_session_id = get_or_create_metadata(meta_conn, drone_file_path, track_file_path, detected_mode)
    print(f"[*] Started Active Flight Session #{current_session_id}")

    data_queue = queue.Queue(maxsize=10000)
    writer = TelemetryWriter(DB_PATH, data_queue)
    writer.start()

    sock = init_socket(ip, port)
    last_timestamp = -1.0
    print("[*] Listening for telemetry... (Press 'R' in-game to reset session, Ctrl+C to stop)")

    try:
        while True:
            data, _ = sock.recvfrom(256)
            frame = parse_packet(data)
            if not frame:
                continue

            # Detect game reset ('R' key restarts timestamp back near 0.0)
            if frame["timestamp"] < last_timestamp and (last_timestamp - frame["timestamp"]) > 1.0:
                print("[!] In-game reset detected. Creating new flight session...")
                current_session_id = get_or_create_metadata(meta_conn, drone_file_path, track_file_path, detected_mode)
                print(f"[*] Started Flight Session #{current_session_id}")

            last_timestamp = frame["timestamp"]

            # Pack database row: session_id + all frame attributes
            row = (
                current_session_id, frame["timestamp"],
                frame["pos_x"], frame["pos_y"], frame["pos_z"],
                frame["att_x"], frame["att_y"], frame["att_z"], frame["att_w"],
                frame["vel_x"], frame["vel_y"], frame["vel_z"],
                frame["gyro_x"], frame["gyro_y"], frame["gyro_z"],
                frame["input_throttle"], frame["input_roll"], frame["input_pitch"], frame["input_yaw"],
                frame["batt_volts"], frame["batt_pct"],
                frame["rpm_lf"], frame["rpm_rf"], frame["rpm_lb"], frame["rpm_rb"]
            )
            data_queue.put(row)

    except KeyboardInterrupt:
        print("\nStopping listener...")
    finally:
        writer.stop()
        writer.join()
        meta_conn.close()
        sock.close()
        print("[*] Pipeline cleanly stopped. Data saved in liftoff_analytics.db")


if __name__ == "__main__":
    main()
