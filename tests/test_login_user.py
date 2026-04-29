import allure

from helpers.api_helpers import login_user


@allure.feature("User Login")
class TestLoginUser:

    @allure.title("Login with existing user credentials - success")
    def test_login_existing_user(self, registered_user):
        user_data, _ = registered_user
        response = login_user({"email": user_data["email"], "password": user_data["password"]})
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "accessToken" in body
        assert "refreshToken" in body

    @allure.title("Login with invalid credentials - error")
    def test_login_invalid_credentials(self):
        response = login_user({"email": "nonexistent@test.com", "password": "wrong_password"})
        assert response.status_code == 401
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "email or password are incorrect"
