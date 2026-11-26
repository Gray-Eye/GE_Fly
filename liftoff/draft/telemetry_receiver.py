"""Telemetry receiver for Liftoff: Micro Drones.

Reads raw IEEE 754 little-endian telemetry buffers over UDP and unpacks them
into Python primitives without blocking.

Packet layout (97 bytes total, little-endian):
    1f  Timestamp
    3f  Position   (x, y, z)
    4f  Attitude   (x, y, z, w)
    3f  Velocity   (x, y, z)
    3f  Gyro       (x, y, z)
    4f  Input      (throttle, roll, pitch, yaw)
    2f  Battery    (volts, pct)
    1B  Motor count
    4f  Motor RPM  (lf, rf, lb, rb)
"""

import socket
import struct

PACKET_FORMAT = "<1f3f4f3f3f4f2f1B4f"
PACKET_SIZE = struct.calcsize(PACKET_FORMAT)  # 97 bytes


def init_socket(ip="127.0.0.1", port=9001):
    """Bind a UDP socket sized to survive the game's physics tick rate."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 65536)
    sock.bind((ip, port))
    return sock


def parse_packet(data: bytes):
    """Unpack a 97-byte telemetry packet into a dict.

    Returns None when the payload is not exactly PACKET_SIZE bytes.
    """
    if len(data) != PACKET_SIZE:
        return None

    raw = struct.unpack(PACKET_FORMAT, data)
    # raw[20] is the motor-count byte; it is not stored as a telemetry field.
    return {
        "timestamp": raw[0],
        "pos_x": raw[1],
        "pos_y": raw[2],
        "pos_z": raw[3],
        "att_x": raw[4],
        "att_y": raw[5],
        "att_z": raw[6],
        "att_w": raw[7],
        "vel_x": raw[8],
        "vel_y": raw[9],
        "vel_z": raw[10],
        "gyro_x": raw[11],
        "gyro_y": raw[12],
        "gyro_z": raw[13],
        "input_throttle": raw[14],
        "input_roll": raw[15],
        "input_pitch": raw[16],
        "input_yaw": raw[17],
        "batt_volts": raw[18],
        "batt_pct": raw[19],
        "rpm_lf": raw[21],
        "rpm_rf": raw[22],
        "rpm_lb": raw[23],
        "rpm_rb": raw[24],
    }
