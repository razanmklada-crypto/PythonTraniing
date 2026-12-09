import time
from nike_project.globals import HOME_URL, MEN_URL, EXPECTED_AMOUNT, PRODUCT_FOR_SELECT_GENDER, PRODUCT_FOR_SEARCH_ONLY
from nike_project.pages.men_page import MenPage
from nike_project.pages.nike_home_page import HomePage
from nike_project.pages.shirt_page import ShirtPage


class TestHomePage():

    #test number 1: Verify that the Shop Adults button displays the correct text
    def test_shop_adults_element(self,setup_playwright):
        page = setup_playwright
        page.goto(HOME_URL) #Open the Nike homepage
        home_page = HomePage(page)
        shop_adults_text = home_page.get_shop_adults_text()
        assert shop_adults_text == "Shop Adults" , "Shop adults button text is not as expected"

    #test number 2: Verify that the Shop Kids link displays the correct text
    def test_shop_kids_element(self,setup_playwright):
        page = setup_playwright
        page.goto(HOME_URL) #Open the Nike homepage
        home_page = HomePage(page)
        shop_kids_text = home_page.get_shop_kids_text()
        assert shop_kids_text == "Shop Kids" , "Shop kids button text is not as expected"

    #test number 3: Verify that clicking the Nike logo navigates to the homepage
    def test_navigation_to_home_page(self, setup_playwright):
        page = setup_playwright
        page.goto(HOME_URL) #Open the home page
        home_page = HomePage(page)
        home_page.click_on_men_button() #Open the men page
        time.sleep(1)
        men_page = MenPage(page)
        men_page.click_nike_logo()
        home_page_url = page.url
        assert home_page_url == "https://www.nike.com/il/" , "Home page url is not as expected"

    #test number 4: Verify that searching for a product displays the number of the results
    def test_search_for_something(self, setup_playwright):
        page = setup_playwright
        page.goto(HOME_URL) #Open the Nike homepage
        home_page = HomePage(page)
        home_page.search_for_product(PRODUCT_FOR_SEARCH_ONLY) #search a shirt
        shirt_page = ShirtPage(page)
        results_count = shirt_page.search_for_shirt()
        new_results_count = results_count.strip("()") #Remove parentheses from the results count
        assert int(new_results_count) > EXPECTED_AMOUNT, "Shirt header is not as expected"
        print("test end")

    # test number 5: Verify that clicking the Men link navigates to the Men page
    def test_navigation_to_men_page(self, setup_playwright):
        page = setup_playwright
        page.goto(HOME_URL) #Open the Nike homepage
        home_page = HomePage(page)
        home_page.click_on_men_button()
        men_page = MenPage(page)
        men_page_title = men_page.get_men_page_title()
        assert men_page_title == "Men", "Men's page title is not as expected"

    #test number 6:  Verify that the user can select a gender filter
    def test_select_gender(self, setup_playwright):
        page = setup_playwright
        page.goto(HOME_URL) #Open the Nike homepage
        home_page = HomePage(page)
        home_page.search_for_product(PRODUCT_FOR_SELECT_GENDER) #search a pants to check the gender selection
        time.sleep(2) #Wait for search results to load
        shirt_page = ShirtPage(page)
        shirt_page.gender_drop_down() #Open the Gender filter
        shirt_page.gender_checkbox() #Select Women


