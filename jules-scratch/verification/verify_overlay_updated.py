import asyncio
from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        file_path = os.path.abspath('jarvis_overlay.html')
        page.goto(f'file://{file_path}')

        # Screenshot vom vollen UI
        page.wait_for_timeout(2500)
        page.screenshot(path='jules-scratch/verification/verification_full_ui.png')

        # Klick auf den Toggle-Button
        page.click('#toggle-ui-btn')

        # Screenshot vom minimierten UI
        page.wait_for_timeout(1000) # Warte auf die Ausblend-Animation
        page.screenshot(path='jules-scratch/verification/verification_minimized_ui.png')

        browser.close()

run()
