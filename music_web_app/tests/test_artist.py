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