import os
from flask import Flask, request, render_template, redirect, url_for
from lib.database_connection import get_flask_database_connection
from lib.album_repository import AlbumRepository
from lib.album import Album
from lib.artist_repository import ArtistRepository
from lib.artist import Artist

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==


# == Example Code Below ==

# GET /emoji
# Returns a smiley face in HTML
# Try it:
#   ; open http://localhost:5001/emoji
@app.route('/emoji', methods=['GET'])
def get_emoji():
    # We use `render_template` to send the user the file `emoji.html`
    # But first, it gets processed to look for placeholders like {{ emoji }}
    # These placeholders are replaced with the values we pass in as arguments
    return render_template('emoji.html', emoji=':)')

#excercise - using templates to return dynamic html
@app.route('/albums', methods=['GET'])
def get_albums():
    connection = get_flask_database_connection(app)
    repository = AlbumRepository(connection)

    # return "\n".join([
    #         str(album) for album in repository.all()
    #     ])
    
    #print(repository.all())    #debugging only prints list of objects
    albums_list = repository.all()

    #pass the python object to the template
    return render_template("music/albums/get_albums.html", albums = albums_list)

#Challenge - using templates to return dynamic html
@app.route('/albums/<int:id>', methods=['GET'])
def get_album(id):
    connection = get_flask_database_connection(app)

    album_repository = AlbumRepository(connection)
    album = album_repository.find(id)

    artist_repository = ArtistRepository(connection)
    artist_list = artist_repository.all()
    return render_template("music/albums/get_album.html", album = album, artists = artist_list)


#Excercise - using forms to send POST request
@app.route('/albums/new', methods=['GET'])
def get_new_album():
    return render_template('music/albums/new.html')


#Create a new album
@app.route('/albums', methods=['POST'])
def create_album():
    #set up the database connection and repository
    connection = get_flask_database_connection(app)
    repository = AlbumRepository(connection)

    #get the fields from the request form
    title = request.form['title']
    release_year = request.form['release_year']

    #create a album obj
    album = Album(None, title, release_year, 1)

    if not album.is_valid():
        return render_template('music/albums/new.html', album = album, errors = album.generate_errors()), 400

    repository.create(album)     #creates db, assigns to album.id and returns album object
    
    return redirect(f"/albums/{album.id}")

##############################################################################
#Challenge - using links to send get requests
@app.route('/artists/<int:id>', methods=['GET'])
def get_artist(id):
    connection = get_flask_database_connection(app)

    artist_repository = ArtistRepository(connection)
    artist = artist_repository.find(id)

    album_repository = AlbumRepository(connection)
    album_list = album_repository.all()
    return render_template("music/artists/get_artist.html", artist = artist, albums = album_list)

#excercise - using links to send get requests
@app.route('/artists', methods=['GET'])
def get_artists():
    connection = get_flask_database_connection(app)
    repository = ArtistRepository(connection)
    
    #print(repository.all())    #debugging only prints list of objects
    artists_list = repository.all()

    #pass the python object to the template
    return render_template("music/artists/get_artists.html", artists = artists_list)


#challenge - using forms to send POST request
@app.route('/artists/new', methods=['GET'])
def get_new_artist():
    return render_template('music/artists/new.html')


#Create a new artist
@app.route('/artists', methods=['POST'])
def create_artist():
    #set up the database connection and repository
    connection = get_flask_database_connection(app)
    repository = ArtistRepository(connection)

    #get the fields from the request form
    name = request.form['name']
    genre = request.form['genre']

    #create a album obj
    artist = Artist(None, name, genre)

    if not artist.is_valid():
        return render_template('music/artists/new.html', artist = artist, errors = artist.generate_errors()), 400

    repository.create(artist)     #creates db, assigns to album.id and returns album object
    
    return redirect(f"/artists/{artist.id}")


##############################################################################

# This imports some more example routes for you to see how they work
# You can delete these lines if you don't need them.
from example_routes import apply_example_routes
apply_example_routes(app)



# == End Example Code ==

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
