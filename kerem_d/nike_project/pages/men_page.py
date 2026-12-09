class MenPage:

    def __init__(self, page):
        self.page = page

    def get_men_page_title(self): # Locate the Men heading and return its text
        men_header = self.page.get_by_role("heading", name="Men", exact=True)
        return men_header.inner_text()


    def click_nike_logo(self): # Click on the Nike logo to navigate to the homepage
        self.page.get_by_label("Nike Homepage").click()
