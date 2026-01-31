from lib.user_repository import UserRepository
from lib.user import User

"""
When we call UserRepository#all
We get a list of User objects reflecting the seed data.
"""
def test_get_all_users(db_connection): # See conftest.py to learn what `db_connection` is.
    db_connection.seed("seeds/chitter_database.sql") # Seed our database with some test data
    repository = UserRepository(db_connection) # Create a new BookRepository

    users = repository.all() # Get all books

    # Assert on the results
    assert users == [
        User(1, 'udayarai@hotmail.co.uk', 'Icecream1!', 'udaya', 'ud87'),
        User(2, 'sarah.jones@example.com', 'Passw0rd!', 'Sarah Jones', 'sarahj'),
        User(3, 'mike.taylor@gmail.com', 'Coffee123$', 'Mike Taylor', 'miket'),
        User(4, 'emma.lee@outlook.com', 'Sunshine@2', 'Emma Lee', 'emma_lee'),
        User(5, 'daniel.kim@yahoo.com', 'StrongPwd9*', 'Daniel Kim', 'dan_k'),
        User(6, 'lucy.wang@mail.com', 'OceanBreeze7!', 'Lucy Wang', 'lucyw')
    ]






