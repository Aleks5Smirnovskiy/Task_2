import allure
import pytest

from data.test_data import generate_user_data
from helpers.api_helpers import delete_user, register_user


@allure.feature("User Registration")
class TestCreateUser:

    @allure.title("Create unique user - success")
    def test_create_unique_user(self):
        user_data = generate_user_data()
        response = register_user(user_data)
        access_token = response.json().get("accessToken")
        try:
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "accessToken" in body
            assert "refreshToken" in body
        finally:
            if access_token:
                delete_user(access_token)

    @allure.title("Create already registered user - error")
    def test_create_duplicate_user(self, registered_user):
        user_data, _ = registered_user
        response = register_user(user_data)
        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "User already exists"

    @allure.title("Create user without required field - error")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field(self, missing_field):
        user_data = generate_user_data()
        del user_data[missing_field]
        response = register_user(user_data)
        assert response.status_code == 403
        body = response.json()
        assert body["success"] is False
        assert "message" in body
