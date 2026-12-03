from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://ecommerce-playground.lambdatest.io/index.php?route=account/register")
    first_name = page.locator("[id='input-firstname']")
    first_name.fill("sami")
    last_name = page.locator("[id='input-lastname']")
    last_name.fill("halabi")
    email = page.locator("[id='input-email']")
    email.fill("sami11@gmail.com")
    password = page.locator("[id='input-password']")
    password.fill("sami123456")


    continue_button = page.get_by_text("Continue")
    continue_button.click()

    current_url = page.url

    assert current_url == "https://www.saucedemo.com/inventory.html" , "Login failed"

    if current_url == "https://www.saucedemo.com/inventory.html":
        print("Login successful")
    else:
        print("Login failed")

    print (f"Page URL: {page.url}")

    browser.close()