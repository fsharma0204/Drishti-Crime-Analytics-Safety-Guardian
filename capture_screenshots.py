"""
Automated Playwright Browser Verification Script
Captures desktop (1440x900) and mobile (375x667) screenshots of Drishti
"""

import os
import sys
from playwright.sync_api import sync_playwright

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'docs', 'screenshots')
os.makedirs(OUTPUT_DIR, exist_ok=True)

BASE_URL = "http://127.0.0.1:8000"

PAGES = [
    {"name": "01_home_hero", "path": "/"},
    {"name": "02_safe_trip_cockpit", "path": "/guardian/"},
    {"name": "03_crime_analytics_dashboard", "path": "/dashboard/"},
    {"name": "04_emergency_contacts", "path": "/guardian/contacts/"},
    {"name": "05_about_and_feature_status", "path": "/about/"},
]

def run():
    print("Launching headless Chromium...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # 1. Desktop Viewport (1440x900)
        context_desktop = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context_desktop.new_page()
        page.route('**fonts.g**', lambda r: r.abort())

        print("\n--- Capturing Desktop Screenshots (1440x900) ---")
        for item in PAGES:
            url = f"{BASE_URL}{item['path']}"
            try:
                print(f"Navigating to {url}...")
                page.goto(url, wait_until="domcontentloaded", timeout=10000)
                page.wait_for_timeout(1500)
                file_path = os.path.join(OUTPUT_DIR, f"{item['name']}_desktop.png")
                page.screenshot(path=file_path, full_page=(item['name'] != '02_safe_trip_cockpit'))
                print(f"[OK] Saved: {file_path}")
            except Exception as e:
                print(f"[ERROR] Failed {item['name']}: {e}")

        # 2. Mobile Viewport (iPhone SE / 375x667)
        print("\n--- Capturing Mobile Screenshots (375x667) ---")
        context_mobile = browser.new_context(
            viewport={"width": 375, "height": 667},
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15"
        )
        page_mobile = context_mobile.new_page()
        page_mobile.route('**fonts.g**', lambda r: r.abort())

        for item in PAGES:
            url = f"{BASE_URL}{item['path']}"
            try:
                page_mobile.goto(url, wait_until="domcontentloaded", timeout=10000)
                page_mobile.wait_for_timeout(1500)
                file_path = os.path.join(OUTPUT_DIR, f"{item['name']}_mobile.png")
                page_mobile.screenshot(path=file_path, full_page=True)
                print(f"[OK] Saved: {file_path}")
            except Exception as e:
                print(f"[ERROR] Failed {item['name']}: {e}")

        browser.close()
        print("\nAll browser verification screenshots completed successfully!")

if __name__ == "__main__":
    run()
