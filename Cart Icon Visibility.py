def test_cart_icon_visibility(setup):
    LoginPage(setup).login("standard_user", "secret_sauce")
    cart_icon = setup.find_element(By.CLASS_NAME, "shopping_cart_link")
    assert cart_icon.is_displayed()
