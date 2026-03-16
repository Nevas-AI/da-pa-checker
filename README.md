# DA/PA & Backlinks Checker

Automated Domain Authority, Page Authority, and Backlinks checker for [nevastech.com](https://www.nevastech.com) using Playwright.

## What It Does

1. **SmallSEOTools** — checks DA, PA, Referring Domains, etc. (batches of 2)
2. **Ahrefs** — checks DR, Backlinks & Linking Websites per URL
3. **Exports** a formatted Excel report
4. **Emails** the report to the manager automatically

## Quick Setup

### 1. Clone & Install
```bash
git clone https://github.com/YOUR_USERNAME/da-pa-checker.git
cd da-pa-checker
pip install playwright python-dotenv openpyxl
playwright install chromium
```

### 2. Configure
```bash
cp .env.example .env
# Edit .env with your Gmail App Password and desired schedule time
```

### 3. Run Manually
```bash
python da_checker_scraper.py
```

### 4. Schedule

**Windows** — Right-click `setup_scheduler.bat` → Run as Administrator

**Linux VPS** — Run:
```bash
sudo ./setup_vps.sh https://github.com/YOUR_USERNAME/da-pa-checker.git
```

## Configuration (.env)

| Variable | Description | Default |
|----------|-------------|---------|
| `GMAIL_USER` | Sender email | `nevasai2025@gmail.com` |
| `GMAIL_APP_PASSWORD` | [Gmail App Password](https://myaccount.google.com/apppasswords) | — |
| `MANAGER_EMAIL` | Recipient email | `prabhupop55@gmail.com` |
| `SCHEDULE_TIME` | Daily run time (24h format) | `08:00` |

## To Change Schedule Time

1. Edit `SCHEDULE_TIME` in `.env` (e.g., `14:30` for 2:30 PM)
2. Re-run the scheduler setup:
   - **Windows**: Run `setup_scheduler.bat` as Admin
   - **Linux**: `sudo ./setup_vps.sh <repo-url>`
