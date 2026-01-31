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