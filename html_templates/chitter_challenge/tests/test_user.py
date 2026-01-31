from lib.user import User

def test_user_constructs_properley():
    user = User(1, "test@gmail.com", "test_password", "test_name", "test_username")

    assert user.user_id == 1
    assert user.email == "test@gmail.com"
    assert user.password == "test_password"
    assert user.name == "test_name"
    assert user.username == "test_username"

def test_users_formats_nicely():
    user = User(1, "test@gmail.com", "test_password", "test_name", "test_username")
    assert str(user) == "User(1, test@gmail.com, test_password, test_name, test_username)"

def test_users_with_same_values_are_equal():
    user1 = User(1, "test@gmail.com", "test_password", "test_name", "test_username")
    user2 = User(1, "test@gmail.com", "test_password", "test_name", "test_username")
    user1 == user2

