from base_page import BasePage

class HomePage(BasePage):
    def get_header_text(self):
        return self.page.inner_text("header")

