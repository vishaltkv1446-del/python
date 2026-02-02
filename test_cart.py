from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage

def test_add_to_cart(setup):
    LoginPage(setup).login("standard_user", "secret_sauce")
    products = ProductsPage(setup)
    products.select_random_products()

    cart = CartPage(setup)
    cart.open_cart()
    assert cart.get_cart_count() == 4
