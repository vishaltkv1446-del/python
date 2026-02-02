from pages.login_page import LoginPage

def test_valid_login(setup):
    login = LoginPage(setup)
    login.login("standard_user", "secret_sauce")
    assert "inventory" in setup.current_url

def test_invalid_login(setup):
    login = LoginPage(setup)
    login.login("invalid_user", "wrong_pwd")
    assert "Epic sadface" in login.get_error()
