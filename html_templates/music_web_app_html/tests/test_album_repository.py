from lib.album_repository import AlbumRepository
from lib.album import Album

"""
When we call AlbumRepository#all
We get a list of Album objects reflecting the seed data.
"""
def test_get_all_albums(db_connection): # See conftest.py to learn what `db_connection` is.
    db_connection.seed("seeds/music_web_app.sql") # Seed our database with some test data
    repository = AlbumRepository(db_connection) 

    albums = repository.all() # Get all books

    # Assert on the results
    assert albums == [
        Album(1, "Dolittle", 2008, 1),
        Album(2, "Surfer Rosa", 2008, 1),
        Album(3, "Love Story", 2008, 3)
    ]


"""
When we call AlbumRepository#create
We get a new record in the database.
"""
def test_create_album(db_connection):
    db_connection.seed("seeds/music_web_app.sql")
    repository = AlbumRepository(db_connection)
    album = Album(None, "Voyage", "2022", "2")
    repository.create(album)

    result = repository.all()

    assert album.id == 4
    assert result == [
        Album(1, "Dolittle", 2008, 1),
        Album(2, "Surfer Rosa", 2008, 1),
        Album(3, "Love Story", 1, 3),
        Album(4, "Voyage", 2022, 2)  
    ]


"""
When we call AlbumRepository#find
we get a single record id matching the find id
"""
def test_find_album(db_connection):
    db_connection.seed("seeds/music_web_app.sql")
    repository = AlbumRepository(db_connection)

    result = repository.find(2)
    assert result == Album(2, "Surfer Rosa", 2008, 1)

