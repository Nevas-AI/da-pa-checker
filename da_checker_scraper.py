"""
Domain Authority & Backlink Checker - Playwright Scraper

1. Checks DA/PA for multiple URLs via smallseotools.com (batches of 5)
2. Checks Backlinks & Linking Websites per URL via ahrefs.com/backlink-checker
All data merged into a single Excel sheet.
Uses real Chrome browser to bypass Cloudflare Turnstile.
"""

import os
import sys

# Fix Windows console encoding
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

import math
from datetime import datetime
from playwright.sync_api import sync_playwright

# ---------------------------------------------------------------------------
# Configuration - nevastech.com
# ---------------------------------------------------------------------------
BASE_DOMAIN = "https://www.nevastech.com"

PAGES_TO_CHECK = [
    "/",
    "/solutions/microsoft-dynamics-365/microsoft-dynamics-365-business-central/",
    "/solutions/microsoft-dynamics-365/",
    "/solutions/dynamics-365-business-central-features",
    "/solutions/dynamics-365-business-central-pricing-licensing",
    "/solutions/dynamics-365-business-central-implementation-plans",
    "/solutions/microsoft-dynamics-365-business-central-on-premise",
    "/solutions/microsoft-dynamics-365-business-central-cloud",
    # "/solutions/microsoft-dynamics-365-business-central-extensions",
    # "/solutions/microsoft-dynamics-365-business-central-consultants",
    # "/solutions/dynamics-365-business-central-training",
    # "/solutions/dynamics-365-business-central-demo-trial-videos",
    # "/solutions/microsoft-dynamics-crm/dynamics-crm-support",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-ax/dynamics-ax-support",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-gp/",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-gp/dynamics-gp-pricing",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-gp/dynamics-gp-upgrade",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-gp/dynamics-gp-support",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-gp/dynamics-gp-training",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-nav/",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-nav/dynamics-nav-support",
    # "/solutions/microsoft-dynamics-erp/microsoft-dynamics-sl/dynamics-sl-support",
    # "/services/dynamics-nav-to-business-central-upgrade",
    # "/services/quickbooks-to-microsoft-dynamics-365-business-central-migration",
    # "/services/microsoft-dynamics-staffing",
    # "/services/support/microsoft-dynamics-365-support/",
    # "/credit-card-processing-solutions/",
    # "/credit-card-processing-solutions/dynamics-365-business-central-credit-card-processing",
    # "/credit-card-processing-solutions/microsoft-dynamics-gp-credit-card-processing",
    # "/sharepoint/",
    # "/about",
    # "/blog/",
    # "/company/global-offices/",
    # "/contact",
    # "/privacy-policy",
    # "/terms-conditions",
    # "/sharepoint/consultation-services",
    # "/sharepoint/application-development",
    # "/sharepoint/portal-development",
    # "/sharepoint/migration-and-upgrades",
    # "/sharepoint/maintenance-and-support",
    # "/sharepoint/health-check-services",
    # "/erp/what-is-erp-system-software",
    # "/erp/erp-software",
    # "/microsoft-dynamics-partner-in-new-jersey",
    # "/microsoft-dynamics-365-partner-in-new-york",
    # "/solutions/microsoft-dynamics-365/business-central-accounting-software",
    # "/solutions/business-central-consulting",
    # "/services/dynamics-gp-to-business-central-migration",
    # "/request-a-quote",
    # "/support",
    # "/schedule-a-demo",
    # "/blog/10-warning-signs-of-choosing-the-wrong-erp-implementation-partner/",
    # "/blog/5-signs-its-time-to-upgrade-your-erp-system/",
    # "/blog/5-steps-for-a-successful-erp-implementation/",
    # "/blog/6-things-to-know-before-upgrading-from-microsoft-dynamics-nav-to-dynamics-365-business-central/",
    # "/blog/7-tips-for-choosing-the-right-erp-software/",
    # "/blog/ai-in-microsoft-dynamics-365-business-central/",
    # "/blog/benefits-of-d365-business-central-for-small-and-medium-business/",
    # "/blog/benefits-of-moving-to-a-cloud-erp-solution/",
    # "/blog/best-erp-software-for-banking-financial-services-in-2025/",
    # "/blog/best-erp-software-for-construction-industry-2025/",
    # "/blog/best-erp-systems-for-2025/",
    # "/blog/bridge-to-the-cloud-moving-from-on-prem-to-cloud-deployments/",
    # "/blog/choosing-the-right-deployment-options-for-dynamics-365-business-central/",
    # "/blog/dynamics-365-business-central-essentials-vs-premium/",
    # "/blog/dynamics-365-business-central-offers-better-security/",
    # "/blog/dynamics-365-business-central-pricing-licensing/",
    # "/blog/dynamics-365-business-central-vs-dynamics-nav-whats-the-difference/",
    # "/blog/dynamics-365-business-central-vs-oracle-netsuite/",
    # "/blog/dynamics-365-business-central-vs-quickbooks/",
    # "/blog/dynamics-365-business-central-vs-sap-business-one/",
    # "/blog/dynamics-gp-vs-dynamics-365-business-central/",
    # "/blog/dynamics-nav-vs-dynamics-365-business-central-whats-the-difference/",
    # "/blog/five-factors-to-consider-when-migrating-from-dynamics-gp-to-dynamics-365-business-central/",
    # "/blog/five-reasons-to-choose-microsoft-dynamics-365-business-central/",
    # "/blog/how-ai-innovation-in-business-central-is-revolutionizing-operations/",
    # "/blog/how-cfos-can-drive-growth-and-profitability-using-business-central/",
    # "/blog/how-does-dynamics-365-business-central-increase-smb-productivity/",
    # "/blog/how-dynamics-365-business-central-benefits-professional-services-firms/",
    # "/blog/how-dynamics-365-business-central-revolutionizes-inventory-management-explore-12-powerful-features/",
    # "/blog/how-erp-system-works-in-an-organization/",
    # "/blog/how-long-does-it-take-to-implement-microsoft-dynamics-365-business-central/",
    # "/blog/how-much-does-it-cost-to-implement-microsoft-dynamics-365-business-central/",
    # "/blog/how-much-does-microsoft-dynamics-365-business-central-cost/",
    # "/blog/how-quickbooks-to-dynamics-365-business-central-migration-helps-distributors-to-manage-inventory/",
    # "/blog/how-to-choose-an-erp-consultant/",
    # "/blog/how-to-choose-the-right-erp-system/",
    # "/blog/how-to-choose-the-right-microsoft-dynamics-365-business-central-partner/",
    # "/blog/how-to-find-the-right-business-central-consultant/",
    # "/blog/how-to-recover-from-a-failed-erp-implementation/",
    # "/blog/how-to-save-up-to-40-percent-when-migrating-to-dynamics-365-business-central/",
    # "/blog/how-to-select-the-right-microsoft-dynamics-implementation-partner/",
    # "/blog/how-to-set-up-approval-workflows-in-business-central/",
    # "/blog/microsoft-announces-price-hikes-for-office-365-and-microsoft-365-from-march-2022/",
    # "/blog/microsoft-dynamics-365-business-central-cloud-or-on-premise-which-one-should-you-choose/",
    # "/blog/microsoft-dynamics-365-business-central-for-construction-companies/",
    # "/blog/microsoft-dynamics-erp-implementation-go-live-checklist/",
    # "/blog/microsoft-dynamics-gp-2016-mainstream-support-ending/",
    # "/blog/microsoft-dynamics-sl-end-of-life/",
    # "/blog/microsoft-dynamics-sl-vs-dynamics-365-business-central/",
    # "/blog/microsoft-erp-what-are-the-main-erp-products-of-microsoft-dynamics/",
    # "/blog/migrate-from-microsoft-dynamics-gp-to-business-central/",
    # "/blog/migrate-from-sage-to-microsoft-dynamics-365-business-central/",
    # "/blog/migrating-dynamics-gp-business-central/",
    # "/blog/migrating-from-dynamics-gp-to-dynamics-365-business-central/",
    # "/blog/migrating-from-quickbooks-to-dynamics-365-business-central/",
    # "/blog/new-and-upcoming-features-in-business-central-in-2024/",
    # "/blog/pros-and-cons-of-working-with-an-implementation-partner/",
    # "/blog/quickbooks-upgrade-to-dynamics-365-business-central/",
    # "/blog/steps-for-dynamics-nav-upgrade-to-business-central/",
    # "/blog/top-10-best-erp-software-for-fashion-apparel-industry/",
    # "/blog/top-10-erp-systems-for-small-businesses-in-2024/",
    # "/blog/top-10-manufacturing-erp-systems/",
    # "/blog/top-10-signs-your-company-needs-an-erp-system/",
    # "/blog/top-5-reasons-to-choose-ms-dynamics-365-business-central/",
    # "/blog/upgrade-assurance-for-microsoft-dynamics-365-business-central/",
    # "/blog/upgrade-your-business-from-quickbooks-to-dynamics-365-business-central/",
    # "/blog/upgrading-from-microsoft-dynamics-nav-to-microsoft-dynamics-365-business-central/",
    # "/blog/what-is-dynamics-365-business-central-essentials/",
    # "/blog/what-is-dynamics-365-business-central-for-iws/",
    # "/blog/what-is-dynamics-365-business-central-premium/",
    # "/blog/what-is-the-best-time-to-migrate-from-microsoft-dynamics-gp-to-business-central/",
    # "/blog/what-is-the-future-of-microsoft-dynamics-gp/",
    # "/blog/why-are-businesses-upgrading-erp-to-dynamics-365-business-central/",
    # "/blog/why-business-central-support-is-crucial-for-success/",
    # "/blog/why-choose-microsoft-dynamics-365-business-central/",
    # "/blog/why-manufacturers-should-choose-microsoft-dynamics-365-business-central/",
    # "/blog/why-on-premise-customers-are-moving-to-the-cloud/",
    # "/blog/why-you-should-upgrade-to-dynamics-365-business-central/",
    # "/blog/migrating-from-legacy-erp-to-dynamics-365-finance-and-supply-chain/",
    # "/blog/what-is-microsoft-dynamics-365-finance-and-operations/",

]

URLS_TO_CHECK = [f"{BASE_DOMAIN}{page}" for page in PAGES_TO_CHECK]

BATCH_SIZE = 2
REPORT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")
SMALLSEO_URL = "https://smallseotools.com/domain-authority-checker/"
AHREFS_URL = "https://ahrefs.com/backlink-checker"
CHROME_USER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "chrome_profile")


def main(ahrefs_only=False):
    """Run both checkers and export to single Excel sheet."""
    os.makedirs(REPORT_DIR, exist_ok=True)
    os.makedirs(CHROME_USER_DATA, exist_ok=True)

    total_urls = len(URLS_TO_CHECK)
    total_batches = math.ceil(total_urls / BATCH_SIZE)

    print(f"[*] Total URLs: {total_urls}")
    print(f"[*] SmallSEOTools: {total_batches} batches of {BATCH_SIZE}")
    print(f"[*] Ahrefs: {total_urls} individual checks")
    print()

    da_results = []       # List of dicts from smallseotools
    ahrefs_data = {}      # url -> {backlinks, linking_websites}

    with sync_playwright() as p:
        # On Linux (VPS), use Playwright's bundled Chromium; on Windows, use installed Chrome
        is_linux = sys.platform.startswith("linux")
        browser_label = "Playwright Chromium" if is_linux else "Chrome"
        print(f"[*] Launching {browser_label} browser ...")

        launch_opts = dict(
            user_data_dir=CHROME_USER_DATA,
            headless=False,
            viewport={"width": 1366, "height": 900},
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
                "--disable-infobars",
                "--disable-dev-shm-usage",
            ],
            ignore_default_args=["--enable-automation"],
        )
        if not is_linux:
            launch_opts["channel"] = "chrome"

        context = p.chromium.launch_persistent_context(**launch_opts)
        context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
            delete window.__playwright; delete window.__pw_manual;
        """)
        page = context.new_page()

        # ==== PART 1: SmallSEOTools DA Batch ====
        if ahrefs_only:
            print(f"\n[*] Skipping Part 1 (SmallSEOTools) - Ahrefs only mode")
        else:
            print(f"\n{'#'*60}")
            print(f"  PART 1: SmallSEOTools - Domain Authority")
            print(f"{'#'*60}")

            for batch_num in range(total_batches):
                s = batch_num * BATCH_SIZE
                e = min(s + BATCH_SIZE, total_urls)
                batch = URLS_TO_CHECK[s:e]

                print(f"\n  BATCH {batch_num+1}/{total_batches} (URLs {s+1}-{e})")
                for u in batch:
                    print(f"    - {u}")

                results = _da_batch(page, batch)
                da_results.extend(results)
                print(f"  -> {len(results)} results")

                if batch_num < total_batches - 1:
                    page.wait_for_timeout(5000)

        # ==== PART 2: Ahrefs per-URL backlink counts ====
        print(f"\n{'#'*60}")
        print(f"  PART 2: Ahrefs - DR, Backlinks & Linking Websites")
        print(f"{'#'*60}")

        for idx, url in enumerate(URLS_TO_CHECK):
            print(f"\n  [{idx+1}/{total_urls}] {url}")
            info = _ahrefs_check(page, url)
            ahrefs_data[url] = info
            print(f"    DR: {info.get('domain_rating','N/A')}  |  Backlinks: {info.get('backlinks','N/A')}  |  Linking Websites: {info.get('linking_websites','N/A')}")

            if idx < total_urls - 1:
                page.wait_for_timeout(3000)

        # Screenshot
        ss = os.path.join(REPORT_DIR, f"da_screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
        page.screenshot(path=ss, full_page=False)
        context.close()

    # ==== PART 3: Merge & Export ====
    print(f"\n{'#'*60}")
    print(f"  PART 3: Exporting to Excel")
    print(f"{'#'*60}")

    # Merge & Export
    if ahrefs_only:
        # Build results from ahrefs data only
        for url, info in ahrefs_data.items():
            da_results.append({
                'domain': url,
                'da': '', 'pa': '', 'rd': '', 'urd': '',
                'il': '', 'ol': '', 'ip': '', 'region': '',
                'ahrefs_domain_rating': info.get('domain_rating', 'N/A'),
                'ahrefs_backlinks': info.get('backlinks', 'N/A'),
                'ahrefs_linking_websites': info.get('linking_websites', 'N/A'),
            })
    else:
        # Merge ahrefs data into da_results
        for r in da_results:
            domain = r.get('domain', '')
            ah = ahrefs_data.get(domain, {})
            r['ahrefs_domain_rating'] = ah.get('domain_rating', 'N/A')
            r['ahrefs_backlinks'] = ah.get('backlinks', 'N/A')
            r['ahrefs_linking_websites'] = ah.get('linking_websites', 'N/A')

    filepath = _export_to_excel(da_results)
    return filepath


# ===================================================================
# SmallSEOTools
# ===================================================================
def _da_batch(page, batch_urls):
    urls_text = "\n".join(batch_urls)
    page.goto(SMALLSEO_URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(4000)

    page.evaluate("() => { const o = document.querySelector('.sample_buttons'); if(o) o.style.display='none'; }")
    page.wait_for_timeout(500)
    ta = page.locator("#urls")
    ta.click(force=True)
    ta.fill("")
    ta.fill(urls_text)
    page.wait_for_timeout(1000)

    _handle_turnstile(page)

    btn = page.locator("#check_validation")
    btn.scroll_into_view_if_needed()
    page.wait_for_timeout(500)
    btn.click()

    return _scrape_da(page, len(batch_urls))


def _handle_turnstile(page):
    for _ in range(5):
        if _ts_solved(page):
            print("      [OK] Turnstile solved!")
            return True
        try:
            for f in page.frames:
                if "challenges.cloudflare.com" in (f.url or ""):
                    try: f.click("body", timeout=3000)
                    except: pass
                    break
            try:
                td = page.locator(".cf-turnstile")
                if td.count() > 0: td.first.click(force=True, timeout=3000)
            except: pass
        except: pass
        if _ts_solved(page):
            print("      [OK] Turnstile solved!")
            return True
        page.wait_for_timeout(5000)
    print("      [WARNING] Turnstile not confirmed, proceeding ...")
    return False


def _ts_solved(page):
    v = page.evaluate("() => { const e=document.querySelector('[name=\"cf-turnstile-response\"]'); return e?e.value:''; }")
    return bool(v and len(v) > 20)


def _scrape_da(page, expected):
    for i in range(120):
        try:
            rc = page.evaluate("() => { const t=document.querySelector('#excel_report_section'); return t ? t.querySelectorAll('tr').length-1 : 0; }")
            if rc >= expected:
                print(f"      [OK] {rc} results loaded (~{i}s)")
                break
            if rc > 0 and i > 30:
                print(f"      [OK] Got {rc}/{expected} (~{i}s)")
                break
        except: pass
        if i % 15 == 0 and i > 0:
            print(f"      ... waiting ({i}s)")
        page.wait_for_timeout(1000)
    else:
        print("      [WARNING] Timed out (120s)")

    try:
        data = page.evaluate("""() => {
            const t=document.querySelector('#excel_report_section');
            if(!t) return [];
            const rows=t.querySelectorAll('tr'), d=[];
            for(let i=1;i<rows.length;i++){
                const c=rows[i].querySelectorAll('td');
                if(c.length>=9) d.push({domain:c[0].textContent.trim(),da:c[1].textContent.trim(),pa:c[2].textContent.trim(),rd:c[3].textContent.trim(),urd:c[4].textContent.trim(),il:c[5].textContent.trim(),ol:c[6].textContent.trim(),ip:c[7].textContent.trim(),region:c[8].textContent.trim()});
            }
            return d;
        }""")
        if data:
            for r in data:
                print(f"      {r['domain'][:50]:50s} DA={r['da']:3s} PA={r['pa']:3s}")
            return data
    except Exception as ex:
        print(f"      [!] Scrape error: {ex}")
    return []


# ===================================================================
# Ahrefs - per URL backlink + linking website count
# ===================================================================
def _ahrefs_check(page, url):
    """Check a single URL on Ahrefs and return DR, backlinks + linking websites count."""
    result = {'domain_rating': 'N/A', 'backlinks': 'N/A', 'linking_websites': 'N/A'}

    try:
        page.goto(AHREFS_URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(3000)

        # Fill input
        inp = page.locator("input[placeholder='Enter domain or URL']")
        inp.click()
        inp.fill(url)
        page.wait_for_timeout(500)

        # Click Check backlinks
        page.locator("button:has-text('Check backlinks')").click()
        page.wait_for_timeout(5000)

        # Handle CF challenge if needed
        _handle_cf(page)

        # Wait for results
        for i in range(45):
            try:
                ready = page.evaluate("""() => {
                    const b = document.body.innerText;
                    return b.includes('Domain Rating') && b.includes('Backlinks');
                }""")
                if ready:
                    page.wait_for_timeout(2000)
                    break
            except: pass
            page.wait_for_timeout(1000)

        # Scrape Backlinks count and Linking websites count from the page text
        # The Ahrefs results page shows:
        #   Domain Rating  |  Backlinks  |  Linking websites
        #   39             |  11K        |  1.0K
        #   (chart)        |  75% dof... |  57% dof...
        data = page.evaluate("""() => {
            var res = {domain_rating: 'N/A', backlinks: 'N/A', linking_websites: 'N/A'};
            var bodyText = document.body.innerText;
            
            // Split body into lines
            var lines = bodyText.split('\\n');
            
            for (var i = 0; i < lines.length; i++) {
                var line = lines[i].trim();
                
                // When we find "Domain Rating" as a standalone line, the DR value is nearby
                if (line === 'Domain Rating' && res.domain_rating === 'N/A') {
                    for (var j = i + 1; j < Math.min(i + 5, lines.length); j++) {
                        var val = lines[j].trim();
                        if (/^[0-9][0-9,.]*[KMB]?$/.test(val)) {
                            res.domain_rating = val;
                            break;
                        }
                    }
                }
                
                // When we find "Backlinks" as a standalone line, the value is nearby
                if (line === 'Backlinks' && res.backlinks === 'N/A') {
                    // Look at next few lines for a number
                    for (var j = i + 1; j < Math.min(i + 5, lines.length); j++) {
                        var val = lines[j].trim();
                        if (/^[0-9][0-9,.]*[KMB]?$/.test(val)) {
                            res.backlinks = val;
                            break;
                        }
                    }
                }
                
                // When we find "Linking websites" as a standalone line
                if (line === 'Linking websites' && res.linking_websites === 'N/A') {
                    for (var j = i + 1; j < Math.min(i + 5, lines.length); j++) {
                        var val = lines[j].trim();
                        if (/^[0-9][0-9,.]*[KMB]?$/.test(val)) {
                            res.linking_websites = val;
                            break;
                        }
                    }
                }
            }
            
            return res;
        }""")

        if data:
            result = data

        # Close the modal if present
        try:
            close_btn = page.locator("button:has(svg path[d*='M7.99993 9.41424'])")
            if close_btn.count() > 0:
                close_btn.first.click(timeout=2000)
                page.wait_for_timeout(500)
        except: pass

    except Exception as ex:
        print(f"    [!] Ahrefs error: {str(ex)[:80]}")

    return result


def _handle_cf(page):
    for _ in range(8):
        try:
            is_cf = page.evaluate("() => document.title.includes('Just a moment') || !!document.querySelector('#challenge-running')")
            if not is_cf:
                return
        except: pass
        try:
            for f in page.frames:
                if "challenges.cloudflare.com" in (f.url or ""):
                    try: f.click("body", timeout=3000)
                    except: pass
                    break
        except: pass
        page.wait_for_timeout(3000)


# ===================================================================
# Excel Export - Single Sheet
# ===================================================================
def _export_to_excel(results):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

    wb = Workbook()
    ws = wb.active
    ws.title = "DA & Backlinks Report"

    hdr_font = Font(name="Calibri", bold=True, size=12, color="FFFFFF")
    hdr_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
    bdr = Border(left=Side(style="thin"), right=Side(style="thin"), top=Side(style="thin"), bottom=Side(style="thin"))
    d_font = Font(name="Calibri", size=11)
    blue = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
    teal = PatternFill(start_color="1F7A5C", end_color="1F7A5C", fill_type="solid")
    light_blue = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
    white = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")

    # Title
    ws.merge_cells("A1:L1")
    ws["A1"] = "Domain Authority & Backlinks Report - Nevas Technologies"
    ws["A1"].font = Font(name="Calibri", bold=True, size=16, color="2F5496")
    ws["A1"].alignment = Alignment(horizontal="center")

    ws.merge_cells("A2:L2")
    ws["A2"] = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  |  Sources: smallseotools.com + ahrefs.com  |  Total: {len(results)} URLs"
    ws["A2"].font = Font(name="Calibri", size=10, italic=True, color="666666")
    ws["A2"].alignment = Alignment(horizontal="center")

    # Headers
    headers = [
        ("S.No", 6, blue),
        ("Domain / URL", 55, blue),
        ("DA", 8, blue),
        ("PA", 8, blue),
        ("RD\n(Referring\nDomains)", 12, blue),
        ("URD\n(Unique Ref.\nDomains)", 14, blue),
        ("IL\n(Inbound\nLinks)", 12, blue),
        ("OL\n(Outbound\nLinks)", 12, blue),
        ("IP Address", 16, blue),
        ("DR\n(Ahrefs)", 10, teal),
        ("Backlinks\n(Ahrefs)", 14, teal),
        ("Linking\nWebsites\n(Ahrefs)", 14, teal),
    ]

    for col, (hdr, width, fill) in enumerate(headers, 1):
        c = ws.cell(row=4, column=col, value=hdr)
        c.font = hdr_font
        c.fill = fill
        c.alignment = hdr_align
        c.border = bdr
        ws.column_dimensions[chr(64 + col) if col <= 9 else None or chr(64 + col)].width = width
    # Fix column J, K and L widths
    ws.column_dimensions["J"].width = 10
    ws.column_dimensions["K"].width = 14
    ws.column_dimensions["L"].width = 14
    ws.row_dimensions[4].height = 45

    # Data
    for row_idx, r in enumerate(results, 5):
        sn = row_idx - 4
        vals = [
            sn, r.get("domain",""), r.get("da",""), r.get("pa",""),
            r.get("rd",""), r.get("urd",""), r.get("il",""), r.get("ol",""),
            r.get("ip",""), r.get("ahrefs_domain_rating","N/A"), r.get("ahrefs_backlinks","N/A"), r.get("ahrefs_linking_websites","N/A"),
        ]
        fill = light_blue if sn % 2 == 1 else white
        for col, val in enumerate(vals, 1):
            c = ws.cell(row=row_idx, column=col, value=val)
            c.font = d_font
            c.fill = fill
            c.border = bdr
            c.alignment = Alignment(horizontal="center" if col != 2 else "left", vertical="center")

    # Summary
    sr = 5 + len(results) + 1
    ws.merge_cells(f"A{sr}:L{sr}")
    ws.cell(row=sr, column=1, value=f"Total: {len(results)} URLs checked").font = Font(name="Calibri", bold=True, size=11, color="2F5496")

    fn = f"da_backlinks_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    fp = os.path.join(REPORT_DIR, fn)
    wb.save(fp)
    print(f"\n[OK] Excel report saved: {fp}")
    return fp


if __name__ == "__main__":
    ahrefs_only = "--ahrefs-only" in sys.argv
    mode_label = "Ahrefs only" if ahrefs_only else "SmallSEOTools + Ahrefs"
    print("=" * 60)
    print("  Domain Authority & Backlink Checker")
    print(f"  {len(URLS_TO_CHECK)} URLs | {mode_label}")
    if ahrefs_only:
        print("  [TEST MODE] Skipping SmallSEOTools, running Ahrefs DR only")
    print("=" * 60)
    result = main(ahrefs_only=ahrefs_only)
    if result:
        print(f"\n[OK] Done! Report: {result}")
    else:
        print("\n[!] No report generated.")
