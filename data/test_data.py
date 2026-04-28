import uuid


def generate_user_data():
    """Generate unique user credentials for tests."""
    unique_id = uuid.uuid4().hex[:8]
    return {
        "email": f"test_{unique_id}@test.com",
        "password": "Test_password_1",
        "name": f"Test User {unique_id}",
    }
