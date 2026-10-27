import socket
import struct
import csv
import time

UDP_IP = "127.0.0.1"
UDP_PORT = 9001

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
print(f"Listening for Liftoff Micro Drones telemetry on {UDP_IP}:{UDP_PORT}...")

csv_filename = f"flight_telemetry_{int(time.time())}.csv"
print(f"{csv_filename} created, prepared to record telemetry (Press Ctrl+C to stop)...")

# Standard Liftoff 97-byte stream:
# Timestamp (1f) + Pos (3f) + Attitude (4f) + Vel (3f) + Gyro (3f) + Input (4f)
# + Battery (2f: voltage, percentage) + MotorRPM (1B motor_count + 4f RPMs)
# NOTE: If your TelemetryConfiguration.json has "MotorRPM" BEFORE "Battery",
# change the end of PACKET_FORMAT to "...4f1B4f2f" and swap the unpacking order below.
PACKET_FORMAT = "<1f3f4f3f3f4f2f1B4f"
EXPECTED_SIZE = struct.calcsize(PACKET_FORMAT)  # 97 bytes

headers = [
    "timestamp",
    "pos_x", "pos_y", "pos_z",
    "att_x", "att_y", "att_z", "att_w",
    "vel_x", "vel_y", "vel_z",
    "gyro_pitch", "gyro_roll", "gyro_yaw",
    "throttle", "yaw", "pitch", "roll",
    "bat_pct", "bat_v",
    "rpm_lf", "rpm_rf", "rpm_lb", "rpm_rb"
]

last_print = 0.0

with open(csv_filename, mode="w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(headers)

    try:
        while True:
            data, addr = sock.recvfrom(1024)

            if len(data) == EXPECTED_SIZE:
                (
                    timestamp,
                    pos_x, pos_y, pos_z,
                    att_x, att_y, att_z, att_w,
                    vel_x, vel_y, vel_z,
                    gyro_pitch, gyro_roll, gyro_yaw,
                    in_throt, in_yaw, in_pitch, in_roll,
                    bat_pct, bat_v,
                    motor_count,
                    rpm_lf, rpm_rf, rpm_lb, rpm_rb
                ) = struct.unpack(PACKET_FORMAT, data)
                packet_count = 0
                # Build row explicitly so columns always match headers
                writer.writerow([
                    timestamp,
                    pos_x, pos_y, pos_z,
                    att_x, att_y, att_z, att_w,
                    vel_x, vel_y, vel_z,
                    gyro_pitch, gyro_roll, gyro_yaw,
                    in_throt, in_yaw, in_pitch, in_roll,
                    bat_pct, bat_v,
                    rpm_lf, rpm_rf, rpm_lb, rpm_rb
                ])
                packet_count += 1
                # Throttle console output (~5 Hz) so printing doesn't lag packet logging
                now = time.monotonic()
                if now - last_print >= 0.2:
                    last_print = now
                    speed = (vel_x**2 + vel_y**2 + vel_z**2) ** 0.5
                    print(
                        f"[{timestamp:6.2f}s] "
                        f"Pos: ({pos_x:5.1f}, {pos_y:5.1f}, {pos_z:5.1f}) m | "
                        f"Speed: {speed:4.1f} m/s | "
                        f"Throttle: {in_throt:4.2f} | "
                        f"Bat: {bat_v:4.2f}V ({bat_pct*100:4.1f}%) | "
                        f"RPM: [{int(rpm_lf)}, {int(rpm_rf)}, {int(rpm_lb)}, {int(rpm_rb)}]"
                    )
            else:
                print(f"[Warning] Received unexpected packet size: {len(data)} bytes (expected {EXPECTED_SIZE})")

    except KeyboardInterrupt:
        print(f"\nSaved {packet_count} records to {csv_filename}")
    finally:
        sock.close()