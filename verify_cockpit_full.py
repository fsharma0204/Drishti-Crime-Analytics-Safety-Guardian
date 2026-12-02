import os
import sys
from playwright.sync_api import sync_playwright

os.makedirs('docs/screenshots', exist_ok=True)

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        
        # 1. Desktop Cockpit
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.route('**fonts.g**', lambda r: r.abort())
        
        print("Navigating to /guardian/ ...", flush=True)
        page.goto('http://127.0.0.1:8000/guardian/', wait_until='domcontentloaded')
        page.wait_for_timeout(2000)
        
        # Screenshot 1: Desktop Initial Standby
        page.screenshot(path='docs/screenshots/cockpit_desktop_initial.png')
        print("Screenshot 1: cockpit_desktop_initial.png saved.", flush=True)
        
        # Start journey simulation via JS click
        print("Clicking Start Live Journey Simulation...", flush=True)
        page.evaluate("document.getElementById('btn-start-demo').click()")
        page.wait_for_timeout(2500)
        
        # Screenshot 2: Driving Active
        page.screenshot(path='docs/screenshots/cockpit_driving_active.png')
        print("Screenshot 2: cockpit_driving_active.png saved.", flush=True)
        
        # Jump directly to Pitampura hazard checkpoint using milestone chip
        print("Clicking Pitampura Checkpoint milestone chip (step 86)...", flush=True)
        page.evaluate("document.querySelector('button[data-step=\"86\"]').click()")
        page.wait_for_timeout(600)
        
        # Screenshot 3: Checkpoint Safety Modal with Radial Timer
        page.screenshot(path='docs/screenshots/cockpit_checkpoint_modal.png')
        print("Screenshot 3: cockpit_checkpoint_modal.png saved.", flush=True)
        
        # Click Simulate Missed Check-In button in modal immediately
        print("Clicking Simulate Missed Check-In button in modal...", flush=True)
        page.evaluate("document.getElementById('btn-modal-sos').click()")
        page.wait_for_timeout(1500)
        
        # Screenshot 4: Distress Escalation (Dynamic Island + Mom's Phone SMS Mockup)
        page.screenshot(path='docs/screenshots/cockpit_distress_escalation.png')
        print("Screenshot 4: cockpit_distress_escalation.png saved.", flush=True)
        
        # Switch to Route 2 (South Corridor)
        print("Switching to Route 2 (South Corridor)...", flush=True)
        page.evaluate("document.getElementById('card-route-2').click()")
        page.wait_for_timeout(2000)
        
        # Screenshot 5: Route 2 Corridor
        page.screenshot(path='docs/screenshots/cockpit_route_south.png')
        print("Screenshot 5: cockpit_route_south.png saved.", flush=True)
        
        # 2. Mobile Responsive View (375x812 iPhone X)
        print("Opening Mobile View (375x812)...", flush=True)
        mobile_page = browser.new_page(viewport={"width": 375, "height": 812})
        mobile_page.route('**fonts.g**', lambda r: r.abort())
        mobile_page.goto('http://127.0.0.1:8000/guardian/', wait_until='domcontentloaded')
        mobile_page.wait_for_timeout(2000)
        mobile_page.screenshot(path='docs/screenshots/cockpit_mobile.png')
        print("Screenshot 6: cockpit_mobile.png saved.", flush=True)
        
        browser.close()
        print("ALL 6 SCREENSHOTS CAPTURED SUCCESSFULLY!", flush=True)

if __name__ == '__main__':
    verify()
