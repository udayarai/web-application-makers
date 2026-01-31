from lib.artist import Artist

"""
Artist constructs with an id, name, genre
"""
def test_Artist_constructs():
    artist = Artist(1, "Pixies", "Rock")
    assert artist.id == 1
    assert artist.name == "Pixies"
    assert artist.genre == "Rock"


"""
We can format artists to strings nicely
"""
def test_Albums_format_nicely():
    artist = Artist(1, "Pixies", "Rock")
    assert str(artist) == "Artist(1, Pixies, Rock)"
    # Try commenting out the `__repr__` method in lib/book.py
    # And see what happens when you run this test again.


"""
We can compare two identical Artists
And have them be equal
"""
def test_artists_are_equal():
    artist1 = Artist(1, "Pixies", "Rock")
    artist2 = Artist(1, "Pixies", "Rock")
    assert artist1 == artist2
    # Try commenting out the `__eq__` method in lib/book.py
    # And see what happens when you run this test again.


"""
check is_valid returns True
if valid title is provided
"""
def test_is_valid_returns_true_when_valid_title_provided():
    assert Artist(1, "Test", "Genre").is_valid() == True
    assert Artist(None, "Test", "Genre").is_valid() == True

"""
check is_valid returns False
if valid title is provided
"""
def test_is_valid_returns_false_when_invalid_title_provided():
    assert Artist(1, "", "Genre").is_valid() == False
    assert Artist(None, "Test Title", "").is_valid() == False
    assert Artist(None, "", "").is_valid() == False
    assert Artist(2, "", "").is_valid() == False
    assert Artist(2, "test1", "").is_valid() == False

"""
We can generate errors for an invalid aAlbum
"""
def test_artist_errors():
    assert Artist(1, "", "").generate_errors() == "Name can't be blank, Genre can't be blank"
    assert Artist(1, "test", "").generate_errors() == "Genre can't be blank"
    assert Artist(1, "", "test genre").generate_errors() == "Name can't be blank"
    assert Artist(1, "test", None).generate_errors() == "Genre can't be blank"
    assert Artist(1, None, "test genre").generate_errors() == "Name can't be blank"
    assert Artist(1, "test", "test genre").generate_errors() == None
    assert Artist(None, "test", "test genre").generate_errors() == None