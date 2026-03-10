#!/bin/bash
# ─────────────────────────────────────────────────────────────
#  BoomScan — GitHub Upload Script
#  Run this inside the Boomscan/ folder on your Kali machine
# ─────────────────────────────────────────────────────────────

set -e  # Exit on any error

REPO_URL="https://github.com/i-am-durga/Boomscan.git"
BRANCH="main"

echo ""
echo "╔══════════════════════════════════════╗"
echo "║     BoomScan — GitHub Uploader       ║"
echo "╚══════════════════════════════════════╝"
echo ""

# ── Check git is installed ──────────────────────────────────
if ! command -v git &> /dev/null; then
    echo "[ERROR] git not found. Install with: sudo apt install git"
    exit 1
fi

# ── Configure git user if not already set ──────────────────
GIT_USER=$(git config --global user.name 2>/dev/null || echo "")
GIT_EMAIL=$(git config --global user.email 2>/dev/null || echo "")

if [ -z "$GIT_USER" ]; then
    read -rp "Enter your GitHub username: " GIT_USER
    git config --global user.name "$GIT_USER"
fi

if [ -z "$GIT_EMAIL" ]; then
    read -rp "Enter your GitHub email: " GIT_EMAIL
    git config --global user.email "$GIT_EMAIL"
fi

echo "[✓] Git user: $GIT_USER <$GIT_EMAIL>"

# ── Initialize repo ─────────────────────────────────────────
if [ ! -d ".git" ]; then
    echo "[→] Initializing git repository..."
    git init
    echo "[✓] Initialized"
else
    echo "[✓] Git already initialized"
fi

# ── Stage all files ─────────────────────────────────────────
echo "[→] Staging all files..."
git add .
echo "[✓] Files staged"
git status --short

# ── Commit ──────────────────────────────────────────────────
echo ""
echo "[→] Creating initial commit..."
git commit -m "🚀 Initial release: BoomScan v1.0.0

- 10 scan modes with guided interactive menu
- Beautiful Rich TUI with color-coded output
- Auto-save reports in TXT, XML, JSON formats
- Non-interactive CLI mode support
- Modular core package (scanner, parser, report)"

echo "[✓] Committed"

# ── Set remote ──────────────────────────────────────────────
if git remote get-url origin &> /dev/null; then
    echo "[✓] Remote 'origin' already set"
else
    echo "[→] Adding remote origin..."
    git remote add origin "$REPO_URL"
    echo "[✓] Remote added: $REPO_URL"
fi

# ── Push ────────────────────────────────────────────────────
echo "[→] Pushing to GitHub ($BRANCH)..."
git branch -M "$BRANCH"
git push -u origin "$BRANCH"

echo ""
echo "╔══════════════════════════════════════════════════════╗"
echo "║  ✅  BoomScan pushed to GitHub successfully!         ║"
echo "║                                                      ║"
echo "║  🔗 https://github.com/i-am-durga/Boomscan          ║"
echo "╚══════════════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo "  → Add topics: nmap kali-linux pentesting python cli"
echo "  → Create a Release: v1.0.0"
echo "  → Star your own repo 🌟"
echo ""
