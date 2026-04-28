import requests

BASE_URL = "https://qa-stellarburgers.education-services.ru"

REGISTER_ENDPOINT = f"{BASE_URL}/api/auth/register"
LOGIN_ENDPOINT = f"{BASE_URL}/api/auth/login"
USER_ENDPOINT = f"{BASE_URL}/api/auth/user"
ORDERS_ENDPOINT = f"{BASE_URL}/api/orders"
INGREDIENTS_ENDPOINT = f"{BASE_URL}/api/ingredients"


def register_user(user_data):
    return requests.post(REGISTER_ENDPOINT, json=user_data)


def login_user(credentials):
    return requests.post(LOGIN_ENDPOINT, json=credentials)


def delete_user(access_token):
    return requests.delete(USER_ENDPOINT, headers={"Authorization": access_token})


def update_user(user_data, access_token=None):
    headers = {"Authorization": access_token} if access_token else {}
    return requests.patch(USER_ENDPOINT, json=user_data, headers=headers)


def get_ingredients():
    return requests.get(INGREDIENTS_ENDPOINT)


def create_order(ingredients, access_token=None):
    headers = {"Authorization": access_token} if access_token else {}
    return requests.post(ORDERS_ENDPOINT, json={"ingredients": ingredients}, headers=headers)


def get_user_orders(access_token=None):
    headers = {"Authorization": access_token} if access_token else {}
    return requests.get(ORDERS_ENDPOINT, headers=headers)
