import socket
import struct
import csv
import time

# --- Configuration ---
UDP_IP = "127.0.0.1"
UDP_PORT = 9001
TARGET_HZ = 10.0
INTERVAL = 1.0 / TARGET_HZ  # 0.10s

PACKET_FORMAT = "<1f3f4f3f3f4f2f1B4f"
PACKET_SIZE = struct.calcsize(PACKET_FORMAT)  # Exactly 97 bytes

csv_filename = f"telemetry_10hz_{int(time.time())}.csv"

# Exact 24 columns matching telemetry output
headers = [
    "Timestamp",
    "PosX", "PosY", "PosZ",
    "AttX", "AttY", "AttZ", "AttW",
    "VelX", "VelY", "VelZ",
    "GyroX", "GyroY", "GyroZ",
    "Throttle", "Roll", "Pitch", "Yaw",
    "Batt_V", "Batt_Pct",
    "RPM_LF", "RPM_RF", "RPM_LB", "RPM_RB"
]

def fmt(val):
    """Format any number safely to 4 decimal places."""
    return f"{float(val):.4f}"

# Initialize UDP Socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 65536)
sock.bind((UDP_IP, UDP_PORT))

print(f"[*] Listening on {UDP_IP}:{UDP_PORT} at {TARGET_HZ}Hz (4 decimals)...")
print(f"[*] Saving to: {csv_filename}")
print("[*] Press Ctrl+C in Git Bash to stop.\n")

last_write_time = 0.0
rows_written = 0

# Use line buffering (buffering=1) so data writes immediately
with open(csv_filename, mode='w', newline='', buffering=1) as f:
    writer = csv.writer(f)
    writer.writerow(headers)

    try:
        while True:
            data, _ = sock.recvfrom(256)
            if len(data) != PACKET_SIZE:
                continue

            current_real_time = time.perf_counter()

            # Rate limit strictly to 10 Hz (every 0.10s)
            if (current_real_time - last_write_time) >= INTERVAL:
                last_write_time = current_real_time

                # Unpack the 97 bytes
                raw = struct.unpack(PACKET_FORMAT, data)

                sim_time = raw[0]
                pos      = raw[1:4]
                att      = raw[4:8]
                vel      = raw[8:11]
                gyro     = raw[11:14]
                ctrl     = raw[14:18]
                batt     = raw[18:20]
                # raw[20] is motor count byte (4)
                rpms     = raw[21:25]

                # Format every field to 4 decimals
                row = [
                    fmt(sim_time),
                    fmt(pos[0]),  fmt(pos[1]),  fmt(pos[2]),
                    fmt(att[0]),  fmt(att[1]),  fmt(att[2]),  fmt(att[3]),
                    fmt(vel[0]),  fmt(vel[1]),  fmt(vel[2]),
                    fmt(gyro[0]), fmt(gyro[1]), fmt(gyro[2]),
                    fmt(ctrl[0]), fmt(ctrl[1]), fmt(ctrl[2]), fmt(ctrl[3]),
                    fmt(batt[0]), fmt(batt[1]),
                    fmt(rpms[0]), fmt(rpms[1]), fmt(rpms[2]), fmt(rpms[3])
                ]

                writer.writerow(row)
                rows_written += 1

                # Periodic terminal indicator every ~2 seconds (20 rows)
                if rows_written % 20 == 0:
                    print(f"Recorded {rows_written} frames... (Latest sim time: {sim_time:.2f}s)", end='\r')

    except KeyboardInterrupt:
        print(f"\n[+] Stopped cleanly. Total rows logged: {rows_written}")
    finally:
        sock.close()