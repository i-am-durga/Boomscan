"""
BoomScan - core/report.py
Handles saving scan results in various formats
"""

import json
import datetime
import os
from pathlib import Path

OUTPUT_DIR = Path("output")


def ensure_output_dir():
    """Create output directory if it doesn't exist."""
    OUTPUT_DIR.mkdir(exist_ok=True)


def generate_filename(target: str, extension: str = "txt") -> str:
    """Generate a timestamped output filename."""
    ensure_output_dir()
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_target = target.replace('/', '_').replace('.', '_').replace(':', '_')
    return str(OUTPUT_DIR / f"boomscan_{safe_target}_{timestamp}.{extension}")


def save_json_report(stdout: str, target: str, scan_name: str, flags: str) -> str:
    """Save a JSON metadata report alongside raw output."""
    ensure_output_dir()
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_target = target.replace('/', '_').replace('.', '_').replace(':', '_')
    json_path = str(OUTPUT_DIR / f"boomscan_{safe_target}_{timestamp}_report.json")

    report = {
        "tool": "BoomScan",
        "version": "1.0.0",
        "author": "i-am-durga",
        "github": "https://github.com/i-am-durga/Boomscan",
        "target": target,
        "scan_type": scan_name,
        "flags_used": flags,
        "timestamp": datetime.datetime.now().isoformat(),
        "raw_output": stdout,
        "open_ports": _extract_open_ports(stdout),
    }

    with open(json_path, 'w') as f:
        json.dump(report, f, indent=2)

    return json_path


def _extract_open_ports(stdout: str) -> list:
    """Extract open port info from nmap output."""
    ports = []
    for line in stdout.split('\n'):
        parts = line.strip().split()
        if len(parts) >= 2 and '/' in parts[0] and 'open' in parts[1]:
            ports.append({
                "port": parts[0],
                "state": parts[1],
                "service": " ".join(parts[2:]) if len(parts) > 2 else ""
            })
    return ports
