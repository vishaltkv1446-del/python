import random
from selenium.webdriver.common.by import By

class ProductsPage:
    def __init__(self, driver):
        self.driver = driver

    products = (By.CLASS_NAME, "inventory_item")
    add_btn = ".//button"

    def select_random_products(self):
        items = self.driver.find_elements(*self.products)
        selected = random.sample(items, 4)
        data = []

        for item in selected:
            name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            price = item.find_element(By.CLASS_NAME, "inventory_item_price").text
            item.find_element(By.XPATH, self.add_btn).click()
            data.append((name, price))

        return data
