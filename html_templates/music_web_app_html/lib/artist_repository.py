from lib.artist import Artist

class ArtistRepository:
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute('SELECT * FROM artists')
        artists = []

        for row in rows:
            item = Artist(row["id"], row["name"], row["genre"])
            artists.append(item)

        return artists
    

    # Create a new artist
    def create(self, artist):
        rows = self._connection.execute('INSERT INTO artists (name, genre) VALUES (%s, %s) RETURNING id', [
                                    artist.name, artist.genre])
        row = rows[0]
        artist.id = row['id']
        return None  
    
    # Find artist 
    def find(self, artist_id):
        rows = self._connection.execute('SELECT * FROM artists WHERE artists.id = %s', [artist_id])
        row = rows[0]
        return Artist(row["id"], row["name"], row["genre"])