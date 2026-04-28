import uuid

import allure
import pytest

from helpers.api_helpers import update_user


@allure.feature("Update User Data")
class TestUpdateUser:

    @allure.title("Update user field with authorization - success")
    @pytest.mark.parametrize("field", ["email", "name", "password"])
    def test_update_user_field_authorized(self, registered_user, field):
        _, access_token = registered_user
        new_values = {
            "email": f"updated_{uuid.uuid4().hex[:8]}@test.com",
            "name": f"Updated Name {uuid.uuid4().hex[:8]}",
            "password": f"NewPassword_{uuid.uuid4().hex[:8]}",
        }
        response = update_user({field: new_values[field]}, access_token)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        # Password is not returned in response; only check email and name
        if field != "password":
            assert body["user"][field] == new_values[field]

    @allure.title("Update user without authorization - error")
    def test_update_user_unauthorized(self):
        response = update_user({"name": "New Name"})
        assert response.status_code == 401
        body = response.json()
        assert body["success"] is False
        assert body["message"] == "You should be authorised"
