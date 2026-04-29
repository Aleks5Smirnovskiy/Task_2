import pytest

from data.test_data import generate_user_data
from helpers.api_helpers import (
    create_order,
    delete_user,
    get_ingredients,
    register_user,
)


@pytest.fixture
def registered_user():
    """Create a unique user before test and delete them after."""
    data = generate_user_data()
    response = register_user(data)
    assert response.status_code == 200, f"Failed to register user: {response.text}"
    access_token = response.json().get("accessToken")
    yield data, access_token
    delete_user(access_token)


@pytest.fixture
def ingredient_ids():
    """Return a list of valid ingredient IDs fetched from the API."""
    response = get_ingredients()
    ingredients = response.json().get("data", [])
    buns = [i["_id"] for i in ingredients if i["type"] == "bun"]
    mains = [i["_id"] for i in ingredients if i["type"] == "main"]
    return [buns[0], mains[0]]


@pytest.fixture
def user_with_order(registered_user, ingredient_ids):
    """Create a user and place one order; cleanup is handled by registered_user."""
    user_data, access_token = registered_user
    create_order(ingredient_ids, access_token)
    return user_data, access_token
