""" 
This program listens to every packet send by the softwre (liftoff: micro drone) at 100Hz.
Sending at 100Hz is the unique&default software rate. 
Reducing to 1 or 10 Hz implies preprocesssing.
Mean values - Sliding window.
"""

import socket
import struct
import csv
import time

UDP_IP = "127.0.0.1"
UDP_PORT = 9001

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

# Generate a unique timestamped filename
csv_filename = f"flight_telemetry_{int(time.time())}.csv"

# Matching 89-byte payload
PACKET_FORMAT = "<1f3f4f3f3f4f1B4f"
EXPECTED_SIZE = struct.calcsize(PACKET_FORMAT)

headers = [
    "timestamp",
    "pos_x", "pos_y", "pos_z",
    "att_x", "att_y", "att_z", "att_w",
    "vel_x", "vel_y", "vel_z",
    "gyro_x", "gyro_y", "gyro_z",
    "throttle", "roll", "pitch", "yaw",
    "rpm_lf", "rpm_rf", "rpm_lb", "rpm_rb"
]

print(f"Recording telemetry to {csv_filename} (Press Ctrl+C to stop)...")

with open(csv_filename, mode='w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    
    packet_count = 0
    try:
        while True:
            data, addr = sock.recvfrom(1024)
            
            if len(data) == EXPECTED_SIZE:
                unpacked = struct.unpack(PACKET_FORMAT, data)
                
                # Filter out the 1-byte motor count (index 18) and keep actual metrics
                row = unpacked[0:18] + unpacked[19:23]
                writer.writerow(row)
                
                packet_count += 1
                if packet_count % 100 == 0:  # Print progress roughly once per second
                    print(f"Logged {packet_count} frames | Time: {unpacked[0]:.2f}s", end="\r")

    except KeyboardInterrupt:
        print(f"\nSaved {packet_count} records to {csv_filename}")
    finally:
        sock.close()