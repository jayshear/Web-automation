from .base_page import BasePage


class HomePage(BasePage):
    """Page object for the microsite homepage."""

    # ------------------------------------------------------------------ #
    # Locators – replace with the real CSS/XPath of your site
    # ------------------------------------------------------------------ #
    URL = "https://template.dev.mhp.ukri.org/"          # ← change to your real URL
    TITLE_TEXT = "h1"                           # e.g. <h1>Welcome</h1>
    CONTACT_LINK = "a[href='/contact']"         # link to contact page

    # ------------------------------------------------------------------ #
    # Actions
    # ------------------------------------------------------------------ #
    def open(self):
        """Open the homepage."""
        self.goto(self.URL)

    def verify_title(self, expected: str):
        """Assert the main heading matches."""
        actual = self.text_content(self.TITLE_TEXT)
        assert actual == expected, f"Title mismatch: expected '{expected}', got '{actual}'"

    def go_to_contact(self):
        """Click the Contact link and return a ContactPage instance."""
        self.click(self.CONTACT_LINK)
        from .contact_page import ContactPage   # lazy import to avoid cycles
        return ContactPage(self.page)