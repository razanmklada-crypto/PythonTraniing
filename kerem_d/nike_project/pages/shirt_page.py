class ShirtPage:
    def __init__(self, page):
        self.page = page

    def search_for_shirt(self):
        # Locate the element that displays the number of search results
        results_count = self.page.locator("[class = 'wall-header__item_count']")
        return results_count.inner_text()

    def gender_drop_down(self): #Select the first Gender button from the two buttons.
        self.page.get_by_role("button", name="Gender").first.click()

    def gender_checkbox(self): #Select the Women checkbox
        self.page.get_by_role("checkbox", name="Women").click()


