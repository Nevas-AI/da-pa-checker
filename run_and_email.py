"""
Run & Email - Orchestrator Script
Runs the DA/PA checker scraper, then emails the Excel report to the manager.
Designed to be triggered by Windows Task Scheduler daily at 8:00 AM.
"""

import os
import sys
import traceback
from datetime import datetime

# Ensure script runs from its own directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)

# Add script directory to path
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

LOG_FILE = os.path.join(SCRIPT_DIR, "reports", "scheduler_log.txt")


def log(message):
    """Append a timestamped message to the log file."""
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


def main():
    log("=" * 60)
    log("SCHEDULED RUN STARTED")
    log("=" * 60)

    report_path = None

    # --- Step 1: Run the scraper ---
    try:
        log("Step 1: Running DA/PA checker scraper ...")
        from da_checker_scraper import main as run_scraper
        report_path = run_scraper(ahrefs_only=False)

        if report_path and os.path.exists(report_path):
            log(f"Step 1 COMPLETE: Report generated -> {report_path}")
        else:
            log("Step 1 FAILED: No report file was generated.")
            log("SCHEDULED RUN FINISHED (with errors)")
            return

    except Exception as ex:
        log(f"Step 1 ERROR: {ex}")
        log(traceback.format_exc())
        log("SCHEDULED RUN FINISHED (with errors)")
        return

    # --- Step 2: Email the report ---
    try:
        log("Step 2: Sending report via email ...")
        from email_report import send_report
        success = send_report(report_path)

        if success:
            log("Step 2 COMPLETE: Email sent to manager.")
        else:
            log("Step 2 FAILED: Email could not be sent. Check .env credentials.")

    except Exception as ex:
        log(f"Step 2 ERROR: {ex}")
        log(traceback.format_exc())

    log("SCHEDULED RUN FINISHED")
    log("")


if __name__ == "__main__":
    main()
