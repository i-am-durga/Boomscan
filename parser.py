"""
BoomScan - core/parser.py
Parses nmap output and renders colorized terminal results
"""

from rich.console import Console
from rich.panel import Panel

console = Console()

PORT_COLORS = {
    "open":     "bold green",
    "closed":   "dim",
    "filtered": "yellow",
    "open|filtered": "yellow",
}

PORT_ICONS = {
    "open":     "●",
    "closed":   "○",
    "filtered": "◌",
    "open|filtered": "◌",
}


def display_results(stdout: str, stderr: str, returncode: int, duration: float, scan_name: str):
    """Parse and pretty-print nmap results."""
    console.print()

    if returncode != 0:
        console.print(Panel(
            f"[bold red]✗ Scan failed (exit code {returncode})[/bold red]\n{stderr}",
            border_style="red"
        ))
        return

    console.print(Panel(
        f"[bold green]✓ {scan_name} completed in {duration:.1f}s[/bold green]",
        border_style="green"
    ))
    console.print()

    for line in stdout.split('\n'):
        _render_line(line)


def _render_line(line: str):
    """Render a single line of nmap output with appropriate color."""
    stripped = line.strip()
    if not stripped:
        console.print()
        return

    # Host header
    if stripped.startswith("Nmap scan report for"):
        console.print(f"[bold cyan]{stripped}[/bold cyan]")

    # Host status
    elif stripped.startswith("Host is up") or stripped.startswith("Host is down"):
        color = "green" if "up" in stripped else "red"
        console.print(f"[{color}]{stripped}[/{color}]")

    # Port line (e.g. "80/tcp open http Apache")
    elif _is_port_line(stripped):
        _render_port_line(stripped)

    # OS info
    elif "OS details" in stripped or stripped.startswith("OS:"):
        console.print(f"[bold magenta]{stripped}[/bold magenta]")

    # MAC address
    elif stripped.startswith("MAC Address"):
        console.print(f"[yellow]{stripped}[/yellow]")

    # Vulnerability finding
    elif "VULNERABLE" in stripped.upper():
        console.print(f"[bold red]⚠  {stripped}[/bold red]")

    # Script output lines
    elif stripped.startswith("|"):
        console.print(f"[dim cyan]{stripped}[/dim cyan]")

    # Everything else
    else:
        console.print(f"[dim]{stripped}[/dim]")


def _is_port_line(line: str) -> bool:
    parts = line.split()
    if len(parts) >= 2 and ('/' in parts[0]):
        return any(state in parts[1] for state in ["open", "closed", "filtered"])
    return False


def _render_port_line(line: str):
    parts = line.split()
    port_proto = parts[0]
    state = parts[1]
    service = " ".join(parts[2:]) if len(parts) > 2 else ""

    color = PORT_COLORS.get(state, "white")
    icon = PORT_ICONS.get(state, " ")

    console.print(
        f"  [{color}]{icon}[/{color}]  "
        f"[white]{port_proto:<22}[/white]"
        f"[{color}]{state:<14}[/{color}]"
        f"[cyan]{service}[/cyan]"
    )
