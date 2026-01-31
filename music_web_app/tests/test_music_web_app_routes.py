"""
POST /albums
    Parameters:
        title: Voyage
        release_year: 2022
        artist_id: 2
    Expected response (200 OK):
"""
def test_post_albums(db_connection, web_client):
    db_connection.seed("seeds/music_web_app.sql")

    response = web_client.post('/albums', data={'title': 'Voyage', 'release_year': '2022', 'artist_id': '2'})
    assert response.status_code == 200
    assert response.data.decode('utf-8') == ""

    response = web_client.get("/albums")

    assert response.status_code == 200
    assert response.data.decode("utf-8") == "\n".join([
        "Album(1, Love Story, 2008, 3)\n" +
        "Album(2, Voyage, 2022, 2)"
    ])

"""
POST /albums
    Parameters:
        None
    Expected response (400 Bad):
    Please provide a title, release_year, artist_id
"""
def test_post_albums_without_params(db_connection, web_client):
    db_connection.seed("seeds/music_web_app.sql")

    response = web_client.post('/albums', data={})
    assert response.status_code == 400
    assert response.data.decode('utf-8') == "Please provide a title, release_year, artist_id"


"""
GET /artists
    Parameters:
        None
    Expected response (200 OK):
    Pixies, ABBA, Taylor Swift, Nina Simone
"""
def test_get_artists(db_connection, web_client):
    db_connection.seed("seeds/music_web_app.sql")

    response = web_client.get('/artists')
    assert response.status_code == 200
    assert response.data.decode('utf-8') == "Pixies, ABBA, Taylor Swift, Nina Simone"



"""
POST /artists
    Parameters:
        name: Wild nothing
        genre: Indie
    Expected response (200 OK):
    No content
"""
def test_post_artists(db_connection, web_client):
    db_connection.seed("seeds/music_web_app.sql")

    response = web_client.post('/artists', data={'name': 'Wild nothing', 'genre': 'Indie'})
    assert response.status_code == 200
    assert response.data.decode('utf-8') == ""

    response = web_client.get("/artists")

    assert response.status_code == 200
    assert response.data.decode("utf-8") == "Pixies, ABBA, Taylor Swift, Nina Simone, Wild nothing"

"""
POST /artists
    Parameters:
        None
    Expected response (400 Bad):
    Please provide a name, genre
"""
def test_post_artists_without_params(db_connection, web_client):
    db_connection.seed("seeds/music_web_app.sql")

    response = web_client.post('/artists', data={})
    assert response.status_code == 400
    assert response.data.decode('utf-8') == "Please provide a name, genre"