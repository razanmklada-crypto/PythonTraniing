from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://parcel-pulse-and-pilots.lovable.app/drivers")

    drivers_button = page.locator("[id='nav-drivers']")
    drivers_button.click()
    page_open = page.locator("[id='page-title']")
    page_open_success = page_open.inner_text()

    print("test ends")
