from playwright.sync_api import Page, expect

"""
GET /albums
    Parameters:
        None
Test we can get all albums
"""
def test_get_albums(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_web_app.sql")

    page.goto(f"http://{test_web_address}/albums")

    #We look at the div tags
    album_items = page.locator(".albums")
    
    expect(album_items).to_have_text([
        "Title: Dolittle, Released: 1989",
        "Title: Surfer Rosa, Released: 1988",
        "Title: Love Story, Released: 2008"
    ])

#Challenge - using templates to return dynamic html
"""
GET /albums
    Parameters:
        2
Test we can get a single album
"""
def test_get_albums_single_album(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_web_app.sql")

    page.goto(f"http://{test_web_address}/albums/2")

    album = page.locator("p")

    expect(album).to_have_text([
        "Release year: 1988\n",
        "Artist: Pixies\n"
        ])
    
#Excercise - using links to GET requests
"""
GET /albums
    Parameters:
        None
Test links works on get all albums
"""
def test_get_albums_link_works_correctly(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_web_app.sql")

    page.goto(f"http://{test_web_address}/albums")

    #click the link with the text 'Dolittle'
    page.click("text=Dolittle")
    
    #then we look for the specific locator which will be in the loaded page
    album_title = page.locator("h1")
    
    expect(album_title).to_have_text([
        "Dolittle"
    ])

#Challenge - using links to send GET requests
"""
GET /artists/<id>
    Parameters:
        int
Test we can get individual artists
"""
def test_get_artists_by_artist_id(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_web_app.sql")

    page.goto(f"http://{test_web_address}/artists/1")

    #We look at the tags
    h1_tag = page.locator("h1")
    genre_p_tag = page.locator(".genre")
    album_title_p_tag = page.locator(".album-title")
    
    expect(h1_tag).to_have_text([
        "Pixies"
    ])
    expect(genre_p_tag).to_have_text("Genre: Rock")

    expect(album_title_p_tag).to_have_text([
        "Dolittle",
        "Surfer Rosa"
    ])

    #click the link with the text 'Dolittle'
    page.click("text=Dolittle")

    #then we look for the specific locator which will be in the loaded page
    album_title = page.locator("h1")
    
    expect(album_title).to_have_text([
        "Dolittle"
    ])


"""
GET /artists
    Parameters:
        None
Test we can get all artists
"""
def test_get_albums(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_web_app.sql")

    page.goto(f"http://{test_web_address}/artists")

    #We look at the div tags
    artist_items_p_tag = page.locator("p")
    
    expect(artist_items_p_tag).to_have_text([
        "Pixies",
        "ABBA",
        "Taylor Swift",
        "Nina Simone"
    ])

    #click the link with the text 'Pixies'
    page.click("text=Pixies")

    #We look at the tags
    h1_tag = page.locator("h1")
    genre_p_tag = page.locator(".genre")
    album_title_p_tag = page.locator(".album-title")
    
    expect(h1_tag).to_have_text([
        "Pixies"
    ])
    expect(genre_p_tag).to_have_text("Genre: Rock")

    expect(album_title_p_tag).to_have_text([
        "Dolittle",
        "Surfer Rosa"
    ])


"""
When we create a new album
It gets added to the albums
"""
def test_create_album(db_connection, page, test_web_address):
    db_connection.seed("seeds/book_store.sql")
    page.goto(f"http://{test_web_address}/albums")

    #we click the link with the text 'Add a new album'
    page.click("text=Add a new album")

    #fillout the field with the title and release date
    page.fill("input[name='title']", "Dancing Queen")

    page.fill("input[name='release_year']", "1976")

    page.click('text="Create Album"')

    #the virtual browser acts like normal browser and goes to next page
    album_title_locator = page.locator("h1")
    release_year_locator = page.locator(".release-year")
    
    expect(album_title_locator).to_have_text("Dancing Queen")
    expect(release_year_locator).to_have_text("Release year: 1976")


"""
If we create a new book without a title or author
We see an error message
"""
def test_create_album_error(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_web_app.sql")
    page.goto(f"http://{test_web_address}/albums")
    page.click("text=Add a new album")
    page.click("text=Create Album")
    errors = page.locator(".t-errors")
    expect(errors).to_have_text("There were errors with your submission: Title can't be blank, Release date can't be blank")



"""
When we create a new artist
It gets added to the artists
"""
def test_create_artist(db_connection, page, test_web_address):
    db_connection.seed("seeds/book_store.sql")
    page.goto(f"http://{test_web_address}/artists")

    #we click the link with the text 'Add a new album'
    page.click("text=Add a new artist")

    #fillout the field with the name and genre
    page.fill("input[name='name']", "Metallica")

    page.fill("input[name='genre']", "Rock")

    page.click('text="Create Artist"')

    #the virtual browser acts like normal browser and goes to next page
    album_title_locator = page.locator("h1")
    genre_locator = page.locator(".genre")
    
    expect(album_title_locator).to_have_text("Metallica")
    expect(genre_locator).to_have_text("Genre: Rock")


"""
If we create a new artist without a name or genre
We see an error message
"""
def test_create_artist_error(db_connection, page, test_web_address):
    db_connection.seed("seeds/music_web_app.sql")
    page.goto(f"http://{test_web_address}/artists")
    page.click("text=Add a new artist")
    page.click("text=Create Artist")
    errors = page.locator(".t-errors")
    expect(errors).to_have_text("There were errors with your submission: Name can't be blank, Genre can't be blank")