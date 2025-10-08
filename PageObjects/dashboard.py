class DashboardPage:
    def __init__(self, page):
        self.page = page

    def searchText(self):
        searchBox = self.page.get_by_role("combobox", name="Search")
        searchBox.fill("QA lead")
        searchBox.press("Enter")

    def selectJob(self):
        self.page.get_by_role("button", name="Jobs", exact=True).click()
        self.page.locator("(//div[contains(@class,'jobs-semantic-search-list')]//li)[1]").click()
        self.page.locator("#jobs-apply-button-id").first.click()
        self.page.pause()





