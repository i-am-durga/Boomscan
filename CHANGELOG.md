# Changelog

All notable changes to BoomScan are documented here.  
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

---

## [1.0.0] — 2025-03-10

### Added
- Interactive TUI with Rich library (color-coded results, spinners, tables)
- 10 built-in scan modes: Quick, Full, Service, OS, Vuln, Stealth, UDP, Aggressive, Ping Sweep, Custom
- Non-interactive CLI mode with `--mode` and `--flags` arguments
- Auto-save scan reports in TXT, XML, grepable, and JSON formats
- Live command preview before scan execution
- Modular `core/` package: `scanner.py`, `parser.py`, `report.py`
- ASCII banner via `assets/banner.txt`
- MIT License
