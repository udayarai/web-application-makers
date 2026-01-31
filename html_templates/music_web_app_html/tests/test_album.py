from lib.album import Album

"""
Album constructs with an id, title, release_year, artist_id
"""
def test_Album_constructs():
    album = Album(1, "Test Title", 1975, 1)
    assert album.id == 1
    assert album.title == "Test Title"
    assert album.release_year == 1975
    assert album.artist_id == 1


"""
We can format books to strings nicely
"""
def test_Albums_format_nicely():
    album = Album(1, "Test Title", 1975, 1)
    assert str(album) == "Album(1, Test Title, 1975, 1)"
    # Try commenting out the `__repr__` method in lib/book.py
    # And see what happens when you run this test again.

"""
We can compare two identical Albums
And have them be equal
"""
def test_albums_are_equal():
    album1 = Album(1, "Test Title", 1975, 1)
    album2 = Album(1, "Test Title", 1975, 1)
    assert album1 == album2
    # Try commenting out the `__eq__` method in lib/book.py
    # And see what happens when you run this test again.

"""
check is_valid returns True
if valid title is provided
"""
def test_is_valid_returns_true_when_valid_title_provided():
    assert Album(1, "Test Title", "1975", 1).is_valid() == True
    assert Album(None, "Test Title", "1975", 1).is_valid() == True

"""
check is_valid returns False
if valid title is provided
"""
def test_is_valid_returns_false_when_invalid_title_provided():
    assert Album(1, "", "1975", 1).is_valid() == False
    assert Album(None, "Test Title", "", 1).is_valid() == False
    assert Album(None, "", "", 1).is_valid() == False
    assert Album(None, "", "", 1).is_valid() == False
    assert Album(None, "test1", "test2", 1).is_valid() == False

"""
We can generate errors for an invalid aAlbum
"""
def test_album_errors():
    assert Album(1, "", "", 1).generate_errors() == "Title can't be blank, Release date can't be blank"
    assert Album(1, "Title", "", 1).generate_errors() == "Release date can't be blank"
    assert Album(1, "", "2005", 1).generate_errors() == "Title can't be blank"
    assert Album(1, "Title", None, 1).generate_errors() == "Release date can't be blank"
    assert Album(1, None, "2005", 1).generate_errors() == "Title can't be blank"
    assert Album(1, "Title", "2005", 1).generate_errors() == None
    assert Album(None, "Title", "2005", 1).generate_errors() == None

