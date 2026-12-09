class HomePage:
    def __init__(self, page):
        self.page = page

    def get_shop_adults_text(self): # Locate the Shop Adults button
        shop_adults_button = self.page.get_by_role("link", name="Shop Adults")
        button_text = shop_adults_button.inner_text()
        return button_text

    def get_shop_kids_text(self): # Locate the Shop Kids button
        shop_kids_button = self.page.get_by_role("link", name="Shop Kids")
        button_text = shop_kids_button.inner_text()
        return button_text

    def click_on_men_button(self): # Locate and click the Men button
        men_button = self.page.get_by_role("link", name="Men", exact=True)
        men_button.click()

    def search_for_product(self, product_name):
        # Open the search field:
        self.page.get_by_placeholder("Search").click()

        # Locate the search input and enter the product name:
        search_field = self.page.locator("[id = 'gn-search-input']")
        search_field.click()
        search_field.fill(product_name)

        # Press Enter to perform the search:
        self.page.keyboard.press("Enter")



