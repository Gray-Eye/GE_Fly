import socket
import struct
import sqlite3
import time

UDP_IP = "127.0.0.1"
UDP_PORT = 9001
DB_NAME = "liftoff_data.db"
BATCH_SIZE = 100  # Flush every 100 frames (~1 sec of flight)

# 1. Initialize SQLite Database & Table
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# Enable Write-Ahead Logging for high-rate ingestion
cursor.execute("PRAGMA journal_mode = WAL;")
cursor.execute("PRAGMA synchronous = NORMAL;")

cursor.execute("""
CREATE TABLE IF NOT EXISTS raw_telemetry (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp REAL,
    pos_x REAL, pos_y REAL, pos_z REAL,
    att_x REAL, att_y REAL, att_z REAL, att_w REAL,
    vel_x REAL, vel_y REAL, vel_z REAL,
    gyro_x REAL, gyro_y REAL, gyro_z REAL,
    throttle REAL, roll REAL, pitch REAL, yaw REAL,
    rpm_lf REAL, rpm_rf REAL, rpm_lb REAL, rpm_rb REAL
);
""")
conn.commit()

# 2. Setup UDP Socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

PACKET_FORMAT = "<1f3f4f3f3f4f1B4f"
EXPECTED_SIZE = struct.calcsize(PACKET_FORMAT)

print(f"Storing telemetry in {DB_NAME} (Press Ctrl+C to stop)...")

batch = []
total_saved = 0

insert_sql = """
INSERT INTO raw_telemetry (
    timestamp, pos_x, pos_y, pos_z,
    att_x, att_y, att_z, att_w,
    vel_x, vel_y, vel_z,
    gyro_x, gyro_y, gyro_z,
    throttle, roll, pitch, yaw,
    rpm_lf, rpm_rf, rpm_lb, rpm_rb
) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
"""

try:
    while True:
        data, addr = sock.recvfrom(1024)
        if len(data) == EXPECTED_SIZE:
            unpacked = struct.unpack(PACKET_FORMAT, data)
            
            # Skip index 18 (motor count byte), append the 22 telemetry variables
            row = unpacked[0:18] + unpacked[19:23]
            batch.append(row)

            # Flush in batches
            if len(batch) >= BATCH_SIZE:
                cursor.executemany(insert_sql, batch)
                conn.commit()
                total_saved += len(batch)
                batch.clear()
                print(f"Saved: {total_saved} frames | Sim Time: {unpacked[0]:.2f}s", end="\r")

except KeyboardInterrupt:
    # Commit remaining items in the buffer before exit
    if batch:
        cursor.executemany(insert_sql, batch)
        conn.commit()
        total_saved += len(batch)
    print(f"\nCollection stopped. Total rows saved: {total_saved}")
finally:
    conn.close()
    sock.close()