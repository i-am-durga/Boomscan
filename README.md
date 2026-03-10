<div align="center">

```
██████╗  ██████╗  ██████╗ ███╗   ███╗    ███████╗ ██████╗ █████╗ ███╗   ██╗
██╔══██╗██╔═══██╗██╔═══██╗████╗ ████║    ██╔════╝██╔════╝██╔══██╗████╗  ██║
██████╔╝██║   ██║██║   ██║██╔████╔██║    ███████╗██║     ███████║██╔██╗ ██║
██╔══██╗██║   ██║██║   ██║██║╚██╔╝██║    ╚════██║██║     ██╔══██║██║╚██╗██║
██████╔╝╚██████╔╝╚██████╔╝██║ ╚═╝ ██║    ███████║╚██████╗██║  ██║██║ ╚████║
╚═════╝  ╚═════╝  ╚═════╝ ╚═╝     ╚═╝    ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
```

### Modern Network Scanner for Kali Linux

**A beautiful, beginner-friendly wrapper around nmap — no flags to memorize.**


[Features](#-features) · [Installation](#-installation) · [Usage](#-usage) · [Scan Modes](#-scan-modes) · [Output](#-output-formats) · [Contributing](#-contributing)

</div>

---

## 📌 What is BoomScan?

BoomScan is a modern, interactive terminal tool that wraps [nmap](https://nmap.org) with a clean interface built using Python's [Rich](https://github.com/Textualize/rich) library. Instead of remembering complex nmap flags, you simply pick a scan mode from a menu and BoomScan handles everything — from building the command to saving and color-coding the results.

> Perfect for beginners learning network security, and fast enough for professionals who want a quick, guided workflow.

---

## ✨ Features

| Feature | Description |
|--------|-------------|
| 🎨 **Beautiful TUI** | Color-coded Rich terminal interface with tables, spinners & panels |
| ⚡ **10 Scan Modes** | Quick recon to deep vulnerability scans — all in a menu |
| 🧠 **No Flag Memorization** | Pick a mode, BoomScan builds the nmap command for you |
| 👀 **Live Command Preview** | See the exact nmap command before running it |
| 💾 **Auto-Save Reports** | TXT, XML, grepable and JSON output with timestamps |
| 🔁 **Interactive Mode** | Guided prompts walk you through every scan step |
| ⚙️ **Custom Mode** | Advanced users can still enter raw nmap flags |
| 🧩 **Modular Codebase** | Clean `core/` package — easy to extend and contribute |

---


## 🚀 Installation

### 1. Prerequisites

```bash
sudo apt update && sudo apt install nmap python3-pip -y
pip install rich --break-system-packages
```

### 2. Clone & Install

```bash
git clone https://github.com/i-am-durga/Boomscan.git
cd Boomscan
chmod +x boom_scan.py
```

### 3. (Optional) Install globally

```bash
sudo ln -sf $(pwd)/boom_scan.py /usr/local/bin/boomscan
# Now run from anywhere:
boomscan
```

---

## 🔧 Usage

### Interactive Mode *(Recommended)*

```bash
python3 boom_scan.py
```

You'll be guided through:
1. Enter target (IP, range, or hostname)
2. Choose a scan mode
3. Optionally add a custom port range
4. Choose output format
5. Watch the live colorized results

---

### Non-Interactive (Quick) Mode

```bash
# Quick scan with defaults
python3 boom_scan.py 192.168.1.1

# Choose a specific mode
python3 boom_scan.py 192.168.1.1 --mode 3

# Pass custom flags directly
python3 boom_scan.py 192.168.1.1 --flags "-sV -p 80,443,8080"

# Scan a subnet
python3 boom_scan.py 192.168.1.0/24 --mode 9
```

---

## 📋 Scan Modes

| # | Mode | Flags | Use Case | Est. Time |
|---|------|-------|----------|-----------|
| 1 | ⚡ Quick Scan | `-T4 -F` | Fast recon, top 100 ports | ~30s |
| 2 | 🔍 Full Port Scan | `-T4 -p-` | Complete port enumeration | 5–10 min |
| 3 | 🔬 Service Detection | `-sV -T4` | What software is running? | ~2 min |
| 4 | 💻 OS Detection | `-O -T4` | Identify the target OS | ~1 min |
| 5 | 🛡️ Vulnerability Scan | `-sV --script=vuln` | Find known CVEs | ~5 min |
| 6 | 👻 Stealth SYN | `-sS -T2` | Quiet, evades basic IDS | ~2 min |
| 7 | 📡 UDP Scan | `-sU --top-ports 100` | UDP service discovery | ~3 min |
| 8 | 💥 Aggressive | `-A -T4` | OS + versions + scripts + traceroute | ~5 min |
| 9 | 🌐 Ping Sweep | `-sn` | Which hosts are alive? | ~20s |
| 10 | ⚙️ Custom | *(user input)* | You know what you're doing | varies |

---

## 📁 Project Structure

```
Boomscan/
├── boom_scan.py              # Entry point — interactive & non-interactive CLI
├── core/
│   ├── __init__.py
│   ├── scanner.py            # nmap command builder & executor
│   ├── parser.py             # Output colorizer & renderer
│   └── report.py             # Report saving (TXT / XML / JSON)
├── assets/
│   └── banner.txt            # ASCII art banner
├── output/                   # Auto-created — stores scan results
├── .github/
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.md
│       └── feature_request.md
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 💾 Output Formats

Results are saved to `output/` with automatic timestamps:

```
output/boomscan_192_168_1_1_20250310_143201.txt
output/boomscan_192_168_1_1_20250310_143201.xml
output/boomscan_192_168_1_1_20250310_143201.gnmap
output/boomscan_192_168_1_1_20250310_143201_report.json
```

| Format | Details |
|--------|---------|
| `.txt` | Human-readable terminal output |
| `.xml` | Machine-parseable, importable to Metasploit, Nessus, etc. |
| `.gnmap` | Grepable — one host per line |
| `_report.json` | Metadata + open port list + raw output |

---

## 🤝 Contributing

Contributions are welcome! Here's how:

```bash
# Fork on GitHub, then:
git clone https://github.com/i-am-durga/Boomscan.git
cd Boomscan
git checkout -b feat/your-feature

# Make your changes
git add .
git commit -m "feat: describe your change"
git push origin feat/your-feature
```

Then open a **Pull Request** — please include a clear description of what you changed and why.

**Ideas welcome:**
- New scan mode presets
- HTML report export
- Target history / session save
- Integration with other Kali tools

---

## ⚠️ Legal Disclaimer

> BoomScan is intended **only** for authorized security testing and educational purposes.
>
> ✅ Scan systems **you own** or have **explicit written permission** to test.  
> ❌ Unauthorized scanning is **illegal** and unethical in most jurisdictions.  
>
> The author accepts **no responsibility** for misuse of this tool.

---

## 📜 License

Copyright © 2025 [i-am-durga](https://github.com/i-am-durga)

---

<div align="center">

Made with ❤️ and lots of terminal sessions.

⭐ **If BoomScan helped you, please star the repo!** ⭐

</div>
