import allure

from helpers.api_helpers import get_user_orders


@allure.feature("Get User Orders")
class TestGetUserOrders:

    @allure.title("Get orders for authorized user - success")
    def test_get_orders_authorized(self, user_with_order):
        _, access_token = user_with_order
        response = get_user_orders(access_token)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "orders" in body

    @allure.title("Get orders for unauthorized user - error")
    def test_get_orders_unauthorized(self):
        response = get_user_orders()
        assert response.status_code == 401
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "You should be authorised"
