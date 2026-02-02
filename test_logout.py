from pages.login_page import LoginPage
from pages.products_page import ProductsPage

def test_logout(setup):
    LoginPage(setup).login("standard_user", "secret_sauce")
    ProductsPage(setup).logout()
    assert "saucedemo.com" in setup.current_url
