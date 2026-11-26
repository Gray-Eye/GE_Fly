"""Normalized SQLite schema for Liftoff telemetry.

Tables:
    drones        - one row per drone spec (inserted once per drone name)
    tracks        - one row per map/track (inserted once per track+env)
    flight_sessions - one row per flight run (created on start / on 'R' reset)
    telemetry_frames - one row per UDP packet, tagged with session_id

Avoids duplicating drone/track metadata on millions of telemetry rows.
"""

import sqlite3

DB_PATH = "liftoff_analytics.db"


def init_database(db_path=DB_PATH):
    """Create tables (if missing), enable WAL, add the time-series index."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 1. Drones Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS drones (
        drone_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        weight_grams REAL,
        motor_kv INTEGER,
        battery_cells INTEGER,
        battery_mah INTEGER,
        prop_diameter REAL,
        camera_tilt_deg REAL
    );
    """)

    # 2. Maps & Tracks Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tracks (
        track_id INTEGER PRIMARY KEY AUTOINCREMENT,
        track_name TEXT,
        environment_name TEXT,
        gate_count INTEGER,
        lap_count INTEGER,
        UNIQUE(track_name, environment_name)
    );
    """)

    # 3. Flight Sessions Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS flight_sessions (
        session_id INTEGER PRIMARY KEY AUTOINCREMENT,
        start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        flight_type TEXT,
        drone_id INTEGER,
        track_id INTEGER,
        FOREIGN KEY (drone_id) REFERENCES drones (drone_id) ON DELETE CASCADE,
        FOREIGN KEY (track_id) REFERENCES tracks (track_id) ON DELETE CASCADE
    );
    """)

    # 4. Telemetry Frames Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS telemetry_frames (
        frame_id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id INTEGER,
        timestamp REAL,
        pos_x REAL, pos_y REAL, pos_z REAL,
        att_x REAL, att_y REAL, att_z REAL, att_w REAL,
        vel_x REAL, vel_y REAL, vel_z REAL,
        gyro_x REAL, gyro_y REAL, gyro_z REAL,
        input_throttle REAL, input_roll REAL, input_pitch REAL, input_yaw REAL,
        batt_volts REAL, batt_pct REAL,
        rpm_lf REAL, rpm_rf REAL, rpm_lb REAL, rpm_rb REAL,
        FOREIGN KEY (session_id) REFERENCES flight_sessions (session_id) ON DELETE CASCADE
    );
    """)

    # Optimize index for time-series queries
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_session_time ON telemetry_frames(session_id, timestamp);")

    # High-ingestion pragmas
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA synchronous = NORMAL;")

    conn.commit()
    conn.close()


def create_views(db_path=DB_PATH):
    """Create the complete-flight telemetry analytics view."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE VIEW IF NOT EXISTS v_flight_telemetry_complete AS
    SELECT
        s.session_id,
        s.flight_type,
        s.start_time,
        d.name AS drone_name,
        d.weight_grams,
        d.motor_kv,
        t.environment_name,
        t.track_name,
        f.timestamp,
        f.pos_x, f.pos_y, f.pos_z,
        f.vel_x, f.vel_y, f.vel_z,
        f.gyro_x, f.gyro_y, f.gyro_z,
        f.input_throttle,
        f.batt_volts,
        f.rpm_lf, f.rpm_rf, f.rpm_lb, f.rpm_rb
    FROM telemetry_frames f
    JOIN flight_sessions s ON f.session_id = s.session_id
    JOIN drones d ON s.drone_id = d.drone_id
    JOIN tracks t ON s.track_id = t.track_id;
    """)

    conn.commit()
    conn.close()
