#!/bin/bash
# ============================================================
#  VPS Setup Script for DA/PA Checker
#  Clones from GitHub, installs dependencies, sets up cron.
#
#  Usage:
#    chmod +x setup_vps.sh && sudo ./setup_vps.sh <GITHUB_REPO_URL>
#
#  Example:
#    sudo ./setup_vps.sh https://github.com/YourUsername/da-pa-checker.git
# ============================================================

set -e

REPO_URL="$1"
PROJECT_DIR="/opt/da-pa-checker"

if [ -z "$REPO_URL" ]; then
    echo ""
    echo "  Usage: sudo ./setup_vps.sh <GITHUB_REPO_URL>"
    echo "  Example: sudo ./setup_vps.sh https://github.com/YourUser/da-pa-checker.git"
    echo ""
    exit 1
fi

echo ""
echo "============================================"
echo "  DA/PA Checker - VPS Setup"
echo "============================================"
echo "  Repo: $REPO_URL"
echo "  Dir:  $PROJECT_DIR"
echo "============================================"
echo ""

# --- 1. System Updates & Dependencies ---
echo "[1/7] Updating system and installing dependencies ..."
apt update && apt upgrade -y
apt install -y python3 python3-pip python3-venv xvfb curl git

# --- 2. Clone from GitHub ---
echo "[2/7] Cloning repository ..."
if [ -d "$PROJECT_DIR/.git" ]; then
    echo "     Project already exists. Pulling latest ..."
    cd "$PROJECT_DIR"
    git pull
else
    git clone "$REPO_URL" "$PROJECT_DIR"
fi

cd "$PROJECT_DIR"
mkdir -p reports data/chrome_profile

# --- 3. Create .env from template if not exists ---
echo "[3/7] Checking .env configuration ..."
if [ ! -f "$PROJECT_DIR/.env" ]; then
    cp "$PROJECT_DIR/.env.example" "$PROJECT_DIR/.env"
    echo "     Created .env from template. You MUST edit it with your credentials:"
    echo "     nano $PROJECT_DIR/.env"
else
    echo "     .env already exists (keeping existing credentials)"
fi

# --- 4. Python virtual environment ---
echo "[4/7] Setting up Python virtual environment ..."
python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install playwright python-dotenv openpyxl

# --- 5. Install Playwright browsers ---
echo "[5/7] Installing Playwright Chromium browser ..."
playwright install chromium
playwright install-deps chromium

# --- 6. Create the cron wrapper script ---
echo "[6/7] Creating cron runner script ..."
cat > "$PROJECT_DIR/cron_runner.sh" << 'CRONEOF'
#!/bin/bash
# Cron wrapper for DA/PA Checker
# Starts Xvfb virtual display, runs the scraper, then emails the report

PROJECT_DIR="/opt/da-pa-checker"
LOG_FILE="$PROJECT_DIR/reports/cron_log.txt"
VENV="$PROJECT_DIR/venv/bin/python3"
DISPLAY_NUM=99

echo "$(date '+%Y-%m-%d %H:%M:%S') - Cron job started" >> "$LOG_FILE"

# Start virtual display (for Cloudflare Turnstile)
export DISPLAY=:$DISPLAY_NUM
Xvfb :$DISPLAY_NUM -screen 0 1366x900x24 &
XVFB_PID=$!
sleep 2

# Run the scraper + email
cd "$PROJECT_DIR"
$VENV run_and_email.py >> "$LOG_FILE" 2>&1

# Cleanup
kill $XVFB_PID 2>/dev/null
echo "$(date '+%Y-%m-%d %H:%M:%S') - Cron job finished" >> "$LOG_FILE"
echo "" >> "$LOG_FILE"
CRONEOF

chmod +x "$PROJECT_DIR/cron_runner.sh"

# --- 7. Setup Cron Job using SCHEDULE_TIME from .env ---
echo "[7/7] Setting up scheduled cron job ..."

# Set timezone to IST
timedatectl set-timezone Asia/Kolkata
echo "     Timezone set to: Asia/Kolkata (IST)"

# Read SCHEDULE_TIME from .env (default: 08:00)
SCHEDULE_TIME=$(grep -E "^SCHEDULE_TIME=" "$PROJECT_DIR/.env" | cut -d'=' -f2 | tr -d ' "'"'" )
if [ -z "$SCHEDULE_TIME" ]; then
    SCHEDULE_TIME="08:00"
fi

CRON_HOUR=$(echo "$SCHEDULE_TIME" | cut -d':' -f1)
CRON_MIN=$(echo "$SCHEDULE_TIME" | cut -d':' -f2)

# Remove old da-pa-checker cron entry and add new one
(crontab -l 2>/dev/null | grep -v "da-pa-checker"; echo "$CRON_MIN $CRON_HOUR * * * $PROJECT_DIR/cron_runner.sh") | crontab -

echo "     Schedule: $SCHEDULE_TIME daily ($CRON_MIN $CRON_HOUR * * *)"

echo ""
echo "============================================"
echo "  Setup Complete!"
echo "============================================"
echo ""
echo "  IMPORTANT — Do these next:"
echo ""
echo "  1. Edit .env with your Gmail App Password:"
echo "     nano $PROJECT_DIR/.env"
echo ""
echo "  2. Test email:"
echo "     cd $PROJECT_DIR && source venv/bin/activate"
echo "     python3 email_report.py --test"
echo ""
echo "  3. Test full pipeline:"
echo "     $PROJECT_DIR/cron_runner.sh"
echo ""
echo "  4. To change schedule time:"
echo "     Edit SCHEDULE_TIME in .env, then re-run:"
echo "     sudo ./setup_vps.sh $REPO_URL"
echo ""
echo "  5. Check cron:"
echo "     crontab -l"
echo ""
