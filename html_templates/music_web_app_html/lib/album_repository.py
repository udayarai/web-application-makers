from lib.album import Album

class AlbumRepository:
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute('SELECT * FROM albums')
        albums = []

        for row in rows:
            item = Album(row["id"], row["title"], row["release_year"], row["artist_id"])
            albums.append(item)

        return albums
    

    # Create a new album
    def create(self, album):
        rows = self._connection.execute('INSERT INTO albums (title, release_year, artist_id) VALUES (%s, %s, %s) RETURNING id', [
                                    album.title, album.release_year, album.artist_id])
        row = rows[0]
        #print(row['id'])
        album.id = row['id']
        return None
    
    #Find existing single album 
    def find(self, album_id):
        rows = self._connection.execute('SELECT * FROM albums' \
        ' WHERE albums.id = %s ', [album_id])
        row = rows[0]
        return Album(row["id"], row["title"], row["release_year"], row["artist_id"])

