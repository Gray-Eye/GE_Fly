"""Metadata extraction for Liftoff: Micro Drones telemetry.

Reads drone specifications (.drone XML), map/track info (.track / .race XML),
and the running scene + flight type from the engine log (Player.log).
"""
import os
import xml.etree.ElementTree as ET


def parse_drone_spec(drone_file_path):
    """Parse a .drone preset XML into a spec dict with safe defaults."""
    try:
        tree = ET.parse(drone_file_path)
        root = tree.getroot()
    except (ET.ParseError, FileNotFoundError):
        return {
            "drone_name": "Custom Micro",
            "weight_grams": 0.0,
            "motor_kv": 0,
            "battery_cells": 1,
            "battery_mah": 300,
            "prop_diameter": 0.0,
            "prop_pitch": 0.0,
            "camera_tilt_deg": 30.0,
        }

    return {
        "drone_name": root.findtext(".//Name", default="Custom Micro"),
        "weight_grams": float(root.findtext(".//Weight", default="0.0")),
        "motor_kv": int(root.findtext(".//Motor/KV", default="0")),
        "battery_cells": int(root.findtext(".//Battery/Cells", default="1")),
        "battery_mah": int(root.findtext(".//Battery/Capacity", default="300")),
        "prop_diameter": float(root.findtext(".//Propeller/Diameter", default="0.0")),
        "prop_pitch": float(root.findtext(".//Propeller/Pitch", default="0.0")),
        "camera_tilt_deg": float(root.findtext(".//Camera/Angle", default="30.0")),
    }


def parse_track_info(track_file_path):
    """Parse a .track / .race XML into a track dict with safe defaults."""
    try:
        tree = ET.parse(track_file_path)
        root = tree.getroot()
    except (ET.ParseError, FileNotFoundError):
        return {
            "track_name": "Free Track",
            "environment_name": "Unknown Map",
            "gate_count": 0,
            "lap_count": 1,
        }

    gate_elements = root.findall(".//Gate") or root.findall(".//Waypoint")
    return {
        "track_name": root.findtext(".//TrackName", default="Free Track"),
        "environment_name": root.findtext(".//Environment", default="Unknown Map"),
        "gate_count": len(gate_elements),
        "lap_count": int(root.findtext(".//Laps", default="1")),
    }


def detect_runtime_state():
    """Scan Player.log for the loaded scene and game mode.

    Returns (current_scene, flight_type).
    """
    log_path = os.path.expandvars(
        r"%USERPROFILE%\AppData\LocalLow\LuGus Studios\Liftoff: Micro Drones\Player.log"
    )
    current_scene = "Unknown"
    flight_type = "FreeFlight"

    if os.path.exists(log_path):
        with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if "Loading scene:" in line:
                    current_scene = line.split("Loading scene:")[-1].strip()
                elif "GameMode:" in line or "Game mode set to" in line:
                    flight_type = line.strip().split()[-1]

    return current_scene, flight_type
