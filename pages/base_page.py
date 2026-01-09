from playwright.sync_api import Page, expect


class BasePage:
    """A helper class that every page uses."""

    def __init__(self, page: Page):
        self.page = page

    def goto(self, url: str):
        """Go to a URL and wait until it's fully loaded."""
        self.page.goto(url)
        expect(self.page).to_have_url(url)

    def click(self, selector: str):
        """Click on any button or link."""
        self.page.locator(selector).click()

    def fill(self, selector: str, value: str):
        """Type text into an input field."""
        self.page.locator(selector).fill(value)

    def get_text(self, selector: str) -> str:
        """Read text from an element (like a heading)."""
        return self.page.locator(selector).text_content().strip()
    
    def text_content(self, selector: str) -> str:
        return self.page.locator(selector).text_content().strip()

    def wait_for_visible(self, selector: str, timeout: int = 10_000):
        self.page.locator(selector).wait_for(state="visible", timeout=timeout)