from selenium.webdriver.common.by import By
from pages.login_page import LoginPage

def test_sort_and_reset(setup):
    LoginPage(setup).login("standard_user", "secret_sauce")

    setup.find_element(By.CLASS_NAME, "product_sort_container") \
         .send_keys("Price (low to high)")

    setup.find_element(By.ID, "react-burger-menu-btn").click()
    setup.find_element(By.ID, "reset_sidebar_link").click()
