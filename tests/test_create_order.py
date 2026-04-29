import allure

from helpers.api_helpers import create_order


@allure.feature("Create Order")
class TestCreateOrder:

    @allure.title("Create order with authorization - success")
    def test_create_order_authorized(self, registered_user, ingredient_ids):
        _, access_token = registered_user
        response = create_order(ingredient_ids, access_token)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "order" in body

    @allure.title("Create order without authorization - success")
    def test_create_order_unauthorized(self, ingredient_ids):
        # Orders can be created without auth; they are simply not linked to any user
        response = create_order(ingredient_ids)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True

    @allure.title("Create order with valid ingredients - order number returned")
    def test_create_order_with_ingredients(self, registered_user, ingredient_ids):
        _, access_token = registered_user
        response = create_order(ingredient_ids, access_token)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "name" in body
        assert body["order"]["number"] > 0

    @allure.title("Create order without ingredients - error")
    def test_create_order_without_ingredients(self, registered_user):
        _, access_token = registered_user
        response = create_order([], access_token)
        assert response.status_code == 400
        body = response.json()
        assert body["success"] is False
        assert "message" in body

    @allure.title("Create order with invalid ingredient hash - error")
    def test_create_order_invalid_ingredient_hash(self, registered_user):
        _, access_token = registered_user
        response = create_order(["invalid_hash_aaa", "invalid_hash_bbb"], access_token)
        assert response.status_code == 500
