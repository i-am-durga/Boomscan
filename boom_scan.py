#!/usr/bin/env python3
"""
BoomScan - Modern Network Scanner (nmap wrapper)
A beautiful, easy-to-use network scanning tool for Kali Linux
"""

import subprocess
import sys
import os
import json
import datetime
import argparse
from pathlib import Path

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.prompt import Prompt, Confirm
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
    from rich.syntax import Syntax
    from rich.columns import Columns
    from rich import box
    from rich.text import Text
    from rich.align import Align
    from rich.layout import Layout
    import rich.markup
except ImportError:
    print("Installing required packages...")
    subprocess.run([sys.executable, "-m", "pip", "install", "rich", "--break-system-packages"], check=True)
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.prompt import Prompt, Confirm
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
    from rich.syntax import Syntax
    from rich.columns import Columns
    from rich import box
    from rich.text import Text
    from rich.align import Align
    from rich.layout import Layout
    import rich.markup

console = Console()

BANNER = """
██████╗  ██████╗  ██████╗ ███╗   ███╗    ███████╗ ██████╗ █████╗ ███╗   ██╗
██╔══██╗██╔═══██╗██╔═══██╗████╗ ████║    ██╔════╝██╔════╝██╔══██╗████╗  ██║
██████╔╝██║   ██║██║   ██║██╔████╔██║    ███████╗██║     ███████║██╔██╗ ██║
██╔══██╗██║   ██║██║   ██║██║╚██╔╝██║    ╚════██║██║     ██╔══██║██║╚██╗██║
██████╔╝╚██████╔╝╚██████╔╝██║ ╚═╝ ██║    ███████║╚██████╗██║  ██║██║ ╚████║
╚═════╝  ╚═════╝  ╚═════╝ ╚═╝     ╚═╝    ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
"""

SCAN_MODES = {
    "1": {
        "name": "Quick Scan",
        "description": "Fast scan of most common 100 ports",
        "flags": "-T4 -F",
        "icon": "⚡",
        "color": "yellow"
    },
    "2": {
        "name": "Full Port Scan",
        "description": "Scan all 65535 ports (thorough)",
        "flags": "-T4 -p-",
        "icon": "🔍",
        "color": "blue"
    },
    "3": {
        "name": "Service & Version Detection",
        "description": "Detect services and software versions",
        "flags": "-sV -T4",
        "icon": "🔬",
        "color": "cyan"
    },
    "4": {
        "name": "OS Detection",
        "description": "Detect operating system of target",
        "flags": "-O -T4",
        "icon": "💻",
        "color": "magenta"
    },
    "5": {
        "name": "Vulnerability Scan",
        "description": "Scan for known vulnerabilities (NSE scripts)",
        "flags": "-sV --script=vuln -T4",
        "icon": "🛡️",
        "color": "red"
    },
    "6": {
        "name": "Stealth SYN Scan",
        "description": "Silent half-open scan (requires root)",
        "flags": "-sS -T2",
        "icon": "👻",
        "color": "green"
    },
    "7": {
        "name": "UDP Scan",
        "description": "Scan UDP ports (slower but important)",
        "flags": "-sU -T4 --top-ports 100",
        "icon": "📡",
        "color": "bright_yellow"
    },
    "8": {
        "name": "Aggressive Scan",
        "description": "OS, version, scripts, traceroute (noisy)",
        "flags": "-A -T4",
        "icon": "💥",
        "color": "bright_red"
    },
    "9": {
        "name": "Ping Sweep",
        "description": "Discover live hosts in a network range",
        "flags": "-sn",
        "icon": "🌐",
        "color": "bright_cyan"
    },
    "10": {
        "name": "Custom Scan",
        "description": "Enter your own nmap flags",
        "flags": None,
        "icon": "⚙️",
        "color": "white"
    }
}

def print_banner():
    console.print(f"[bold cyan]{BANNER}[/bold cyan]")
    console.print(Align.center("[bold white]Modern Network Scanner for Kali Linux[/bold white]"))
    console.print(Align.center("[dim]Powered by nmap | Built for professionals[/dim]"))
    console.print()

def check_nmap():
    result = subprocess.run(["which", "nmap"], capture_output=True, text=True)
    if result.returncode != 0:
        console.print("[bold red]✗ nmap not found![/bold red]")
        console.print("[yellow]Install with: sudo apt install nmap[/yellow]")
        sys.exit(1)
    else:
        result2 = subprocess.run(["nmap", "--version"], capture_output=True, text=True)
        version_line = result2.stdout.split('\n')[0] if result2.stdout else "Unknown"
        console.print(f"[green]✓ nmap detected:[/green] [dim]{version_line}[/dim]")

def show_scan_menu():
    table = Table(
        title="[bold cyan]Available Scan Modes[/bold cyan]",
        box=box.ROUNDED,
        border_style="cyan",
        show_header=True,
        header_style="bold magenta"
    )
    table.add_column("#", style="bold white", width=4)
    table.add_column("Icon", width=4)
    table.add_column("Scan Type", style="bold")
    table.add_column("Description", style="dim")
    table.add_column("Flags", style="cyan")

    for key, mode in SCAN_MODES.items():
        flags_display = mode["flags"] if mode["flags"] else "[italic]custom[/italic]"
        table.add_row(
            f"[bold]{key}[/bold]",
            mode["icon"],
            f"[{mode['color']}]{mode['name']}[/{mode['color']}]",
            mode["description"],
            f"[dim]{flags_display}[/dim]"
        )

    console.print(table)
    console.print()

def get_target():
    console.print(Panel(
        "[bold]Enter your target:[/bold]\n"
        "[dim]Examples: 192.168.1.1 | 192.168.1.0/24 | 10.0.0.1-50 | scanme.nmap.org[/dim]",
        border_style="cyan",
        title="[bold cyan]Target[/bold cyan]"
    ))
    target = Prompt.ask("[bold cyan]Target[/bold cyan]")
    return target.strip()

def get_scan_choice():
    show_scan_menu()
    while True:
        choice = Prompt.ask("[bold cyan]Select scan mode[/bold cyan]", default="1")
        if choice in SCAN_MODES:
            return choice
        console.print("[red]Invalid choice. Please enter 1-10.[/red]")

def get_output_format():
    console.print()
    table = Table(box=box.SIMPLE, show_header=False)
    table.add_column("Opt", style="bold cyan", width=4)
    table.add_column("Format")
    table.add_row("1", "Normal (terminal output only)")
    table.add_row("2", "Save as TXT file")
    table.add_row("3", "Save as XML file")
    table.add_row("4", "Save all formats (TXT + XML + grepable)")
    console.print(Panel(table, title="[bold cyan]Output Format[/bold cyan]", border_style="cyan"))
    return Prompt.ask("[bold cyan]Output format[/bold cyan]", default="1")

def build_command(target, flags, output_format, output_file=None):
    cmd = ["nmap"]
    cmd.extend(flags.split())
    
    if output_format == "2" and output_file:
        cmd.extend(["-oN", output_file])
    elif output_format == "3" and output_file:
        cmd.extend(["-oX", output_file])
    elif output_format == "4" and output_file:
        base = output_file.replace('.txt', '')
        cmd.extend(["-oA", base])
    
    cmd.append(target)
    return cmd

def run_scan(cmd, scan_name):
    cmd_str = " ".join(cmd)
    
    console.print()
    console.print(Panel(
        f"[bold green]Command:[/bold green] [cyan]{cmd_str}[/cyan]",
        title="[bold]Executing Scan[/bold]",
        border_style="green"
    ))
    console.print()
    
    start_time = datetime.datetime.now()
    
    with console.status(f"[bold cyan]Running {scan_name}...[/bold cyan]", spinner="dots12"):
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        stdout, stderr = process.communicate()
    
    end_time = datetime.datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    return stdout, stderr, process.returncode, duration

def display_results(stdout, stderr, returncode, duration, scan_name):
    console.print()
    
    if returncode == 0:
        console.print(Panel(
            f"[bold green]✓ {scan_name} completed in {duration:.1f}s[/bold green]",
            border_style="green"
        ))
        console.print()
        
        # Parse and display results beautifully
        lines = stdout.split('\n')
        for line in lines:
            if line.startswith('Nmap scan report for'):
                console.print(f"[bold cyan]{line}[/bold cyan]")
            elif 'open' in line and '/tcp' in line or '/udp' in line:
                parts = line.split()
                if len(parts) >= 3:
                    port_proto = parts[0]
                    state = parts[1]
                    service = ' '.join(parts[2:])
                    if 'open' in state:
                        console.print(f"  [bold green]●[/bold green] [white]{port_proto:<20}[/white] [green]{state:<12}[/green] [cyan]{service}[/cyan]")
                    elif 'closed' in state:
                        console.print(f"  [red]○[/red] [dim]{port_proto:<20} {state:<12} {service}[/dim]")
                    elif 'filtered' in state:
                        console.print(f"  [yellow]◌[/yellow] [dim]{port_proto:<20}[/dim] [yellow]{state:<12}[/yellow] [dim]{service}[/dim]")
                    else:
                        console.print(f"  [dim]{line}[/dim]")
            elif line.startswith('Host is up') or line.startswith('Host is down'):
                status_color = "green" if "up" in line else "red"
                console.print(f"[{status_color}]{line}[/{status_color}]")
            elif 'OS details' in line or 'OS:' in line:
                console.print(f"[bold magenta]{line}[/bold magenta]")
            elif line.startswith('MAC Address'):
                console.print(f"[yellow]{line}[/yellow]")
            elif 'VULNERABLE' in line.upper():
                console.print(f"[bold red]⚠  {line}[/bold red]")
            elif line.startswith('|'):
                console.print(f"[dim cyan]{line}[/dim cyan]")
            elif line.strip():
                console.print(f"[dim]{line}[/dim]")
    else:
        console.print(Panel(
            f"[bold red]✗ Scan failed (exit code {returncode})[/bold red]\n{stderr}",
            border_style="red"
        ))

def save_report(stdout, target, scan_name, output_file):
    report = {
        "tool": "BoomScan",
        "target": target,
        "scan_type": scan_name,
        "timestamp": datetime.datetime.now().isoformat(),
        "raw_output": stdout
    }
    
    json_file = output_file.replace('.txt', '_report.json')
    with open(json_file, 'w') as f:
        json.dump(report, f, indent=2)
    
    console.print(f"\n[green]✓ JSON report saved:[/green] [cyan]{json_file}[/cyan]")

def interactive_mode():
    print_banner()
    check_nmap()
    console.print()
    
    while True:
        # Get target
        target = get_target()
        if not target:
            console.print("[red]No target provided. Exiting.[/red]")
            break
        
        # Get scan mode
        choice = get_scan_choice()
        mode = SCAN_MODES[choice]
        
        # Handle custom flags
        if mode["flags"] is None:
            flags = Prompt.ask("[bold cyan]Enter custom nmap flags[/bold cyan]")
        else:
            flags = mode["flags"]
        
        # Optional port range for applicable scans
        if choice not in ["9"]:
            add_ports = Confirm.ask("[cyan]Specify custom port range?[/cyan]", default=False)
            if add_ports:
                ports = Prompt.ask("[cyan]Port range (e.g., 80,443 or 1-1000)[/cyan]")
                if "-p" not in flags:
                    flags += f" -p {ports}"
        
        # Output format
        out_format = get_output_format()
        output_file = None
        if out_format != "1":
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_target = target.replace('/', '_').replace('.', '_')
            output_file = f"boomscan_{safe_target}_{timestamp}.txt"
        
        # Build and run
        cmd = build_command(target, flags, out_format, output_file)
        stdout, stderr, returncode, duration = run_scan(cmd, mode["name"])
        display_results(stdout, stderr, returncode, duration, mode["name"])
        
        if output_file and returncode == 0:
            console.print(f"\n[green]✓ Results saved:[/green] [cyan]{output_file}[/cyan]")
            save_report(stdout, target, mode["name"], output_file)
        
        console.print()
        again = Confirm.ask("[bold cyan]Run another scan?[/bold cyan]", default=True)
        if not again:
            console.print("\n[bold cyan]Thanks for using BoomScan! Stay ethical. 🔒[/bold cyan]\n")
            break

def main():
    parser = argparse.ArgumentParser(description="BoomScan - Modern nmap wrapper")
    parser.add_argument("target", nargs="?", help="Target IP/hostname/range")
    parser.add_argument("--mode", choices=[str(i) for i in range(1, 11)], default=None, help="Scan mode (1-10)")
    parser.add_argument("--flags", default=None, help="Custom nmap flags")
    args = parser.parse_args()
    
    if args.target:
        # Quick mode - non-interactive
        print_banner()
        check_nmap()
        flags = args.flags or (SCAN_MODES[args.mode]["flags"] if args.mode else "-T4 -F")
        mode_name = SCAN_MODES[args.mode]["name"] if args.mode else "Quick Scan"
        cmd = build_command(args.target, flags, "1", None)
        stdout, stderr, returncode, duration = run_scan(cmd, mode_name)
        display_results(stdout, stderr, returncode, duration, mode_name)
    else:
        # Interactive mode
        interactive_mode()

if __name__ == "__main__":
    main()
