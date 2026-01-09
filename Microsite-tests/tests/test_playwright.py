from playwright.sync_api import sync_playwright

def test_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) # Set headless=False to show browser
        page = browser.new_page()
        page.goto("https://example.com")
        browser.close()