def test_cart_product_details(setup):
    LoginPage(setup).login("standard_user", "secret_sauce")
    products = ProductsPage(setup)
    selected_products = products.select_random_products()

    cart = CartPage(setup)
    cart.open_cart()

    cart_items = setup.find_elements(By.CLASS_NAME, "inventory_item_name")
    cart_names = [item.text for item in cart_items]

    for product, _ in selected_products:
        assert product in cart_names
