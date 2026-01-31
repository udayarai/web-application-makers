from lib.artist_repository import ArtistRepository
from lib.artist import Artist

"""
When we call ArtistRepository#all
We get a list of Artist objects reflecting the seed data.
"""
def test_get_all_artists(db_connection): # See conftest.py to learn what `db_connection` is.
    db_connection.seed("seeds/music_web_app.sql") # Seed our database with some test data
    repository = ArtistRepository(db_connection) 

    artists = repository.all() # Get all bartists

    # Assert on the results
    assert artists == [
        Artist(1, "Pixies", "Rock"),
        Artist(2, "ABBA", "Disco"),
        Artist(3, "Taylor Swift", "Pop"),
        Artist(4, "Nina Simone", "Jazz")
    ]


"""
When we call ArtistRepository#create
We get a new artist in the database.
"""
def test_create_artist(db_connection):
    db_connection.seed("seeds/music_web_app.sql")
    repository = ArtistRepository(db_connection)

    artist = Artist(None, "Wild nothing", "Indie")
    repository.create(artist)

    result = repository.all()
    assert artist.id == 5
    assert result == [
        Artist(1, "Pixies", "Rock"),
        Artist(2, "ABBA", "Disco"),
        Artist(3, "Taylor Swift", "Pop"),
        Artist(4, "Nina Simone", "Jazz"),
        Artist(5, "Wild nothing", "Indie")
    ]


"""
When we call ArtistRepository#find 
it shows details for a single artist corresponding to the artist id
"""
def test_find_artist(db_connection):
    db_connection.seed("seeds/music_web_app.sql")
    repository = ArtistRepository(db_connection)

    result = repository.find(2)
    assert result == Artist(2, "ABBA", "Disco")
    