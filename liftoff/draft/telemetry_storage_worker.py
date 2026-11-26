"""Telemetry storage worker.

Decouples socket capture from disk I/O: frames are pushed onto a thread-safe
Queue and flushed to SQLite in batches inside a transaction, with WAL enabled
for high ingestion rates (~60-240 Hz physics tick).
"""

import sqlite3
import threading
import queue

INSERT_SQL = """
    INSERT INTO telemetry_frames (
        session_id, timestamp, pos_x, pos_y, pos_z,
        att_x, att_y, att_z, att_w, vel_x, vel_y, vel_z,
        gyro_x, gyro_y, gyro_z, input_throttle, input_roll,
        input_pitch, input_yaw, batt_volts, batt_pct,
        rpm_lf, rpm_rf, rpm_lb, rpm_rb
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""


class TelemetryWriter(threading.Thread):
    def __init__(self, db_path: str, data_queue: queue.Queue, batch_size=100):
        super().__init__(daemon=True)
        self.db_path = db_path
        self.data_queue = data_queue
        self.batch_size = batch_size
        self.running = True

    def run(self):
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA synchronous = NORMAL;")

        batch = []
        while self.running or not self.data_queue.empty():
            try:
                item = self.data_queue.get(timeout=0.1)
                batch.append(item)
                if len(batch) >= self.batch_size:
                    conn.executemany(INSERT_SQL, batch)
                    conn.commit()
                    batch.clear()
            except queue.Empty:
                if batch:
                    conn.executemany(INSERT_SQL, batch)
                    conn.commit()
                    batch.clear()

        conn.close()

    def stop(self):
        self.running = False
