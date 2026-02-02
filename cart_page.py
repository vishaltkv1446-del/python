from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver

    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    cart_items = (By.CLASS_NAME, "cart_item")

    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()

    def get_cart_count(self):
        return len(self.driver.find_elements(*self.cart_items))
