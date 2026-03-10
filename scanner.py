"""
BoomScan - core/scanner.py
Handles nmap command building and execution
"""

import subprocess
import datetime
from rich.console import Console

console = Console()

SCAN_MODES = {
    "1":  {"name": "Quick Scan",           "flags": "-T4 -F",                    "icon": "⚡"},
    "2":  {"name": "Full Port Scan",        "flags": "-T4 -p-",                   "icon": "🔍"},
    "3":  {"name": "Service Detection",     "flags": "-sV -T4",                   "icon": "🔬"},
    "4":  {"name": "OS Detection",          "flags": "-O -T4",                    "icon": "💻"},
    "5":  {"name": "Vulnerability Scan",    "flags": "-sV --script=vuln -T4",     "icon": "🛡️"},
    "6":  {"name": "Stealth SYN Scan",      "flags": "-sS -T2",                   "icon": "👻"},
    "7":  {"name": "UDP Scan",              "flags": "-sU -T4 --top-ports 100",   "icon": "📡"},
    "8":  {"name": "Aggressive Scan",       "flags": "-A -T4",                    "icon": "💥"},
    "9":  {"name": "Ping Sweep",            "flags": "-sn",                       "icon": "🌐"},
    "10": {"name": "Custom Scan",           "flags": None,                        "icon": "⚙️"},
}


def check_nmap() -> bool:
    """Check if nmap is installed and accessible."""
    result = subprocess.run(["which", "nmap"], capture_output=True, text=True)
    return result.returncode == 0


def get_nmap_version() -> str:
    """Return nmap version string."""
    result = subprocess.run(["nmap", "--version"], capture_output=True, text=True)
    if result.returncode == 0:
        return result.stdout.split('\n')[0]
    return "Unknown"


def build_command(target: str, flags: str, ports: str = None, output_file: str = None, output_format: str = "1") -> list:
    """Build the nmap command list."""
    cmd = ["nmap"]
    cmd.extend(flags.split())

    if ports:
        if "-p" not in flags:
            cmd.extend(["-p", ports])

    if output_format == "2" and output_file:
        cmd.extend(["-oN", output_file])
    elif output_format == "3" and output_file:
        cmd.extend(["-oX", output_file])
    elif output_format == "4" and output_file:
        base = output_file.replace('.txt', '')
        cmd.extend(["-oA", base])

    cmd.append(target)
    return cmd


def run_scan(cmd: list) -> tuple:
    """
    Execute nmap scan and return (stdout, stderr, returncode, duration_seconds).
    """
    start = datetime.datetime.now()

    with console.status("[bold cyan]Scanning...[/bold cyan]", spinner="dots12"):
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        stdout, stderr = process.communicate()

    duration = (datetime.datetime.now() - start).total_seconds()
    return stdout, stderr, process.returncode, duration
