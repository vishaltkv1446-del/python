from selenium.webdriver.common.by import By

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver

    def complete_checkout(self):
        self.driver.find_element(By.ID, "checkout").click()
        self.driver.find_element(By.ID, "first-name").send_keys("Test")
        self.driver.find_element(By.ID, "last-name").send_keys("User")
        self.driver.find_element(By.ID, "postal-code").send_keys("560001")
        self.driver.find_element(By.ID, "continue").click()
        self.driver.save_screenshot("reports/order.png")
        self.driver.find_element(By.ID, "finish").click()
