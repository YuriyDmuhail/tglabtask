class ByCatContract:
    """Контракт для отримання товарів за категорією"""
    path = "/bycat"
    expected_status = 200

class SignUpContract:
    path = "/signup"
    expected_status = 200

class LoginContract:
    path = "/login"
    expected_status = 200

class CartContract:
    add_path = "/addtocart"
    view_path = "/viewcart"
    delete_path = "/deleteitem"
    expected_status = 200