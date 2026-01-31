_Copy this recipe template to design and create a database table from a specification._

## 1. Extract nouns from the user stories or specification

```
# Request:
GET /artists

# Expected response (200 OK)
Pixies, ABBA, Taylor Swift, Nina Simone

# Request:
POST / artists
# With body parameters:
name = Wild nothing
genre = Indie

# Expected response (200 OK)
(No content)

# Then subsequent request:
GET /artists

# Expected response (200 OK)
Pixies, ABBA, Taylor Swift, Nina Simone, Wild nothing

```

```
Nouns:

artists, name, genre
```

## 2. Infer the Table Name and Columns

Put the different nouns in this table. Replace the example with your own nouns.

| Record                | Properties                        |
| --------------------- | ------------------- --------------|
| artists               | id, name, genre  


## 3. Decide the column types

[Here's a full documentation of PostgreSQL data types](https://www.postgresql.org/docs/current/datatype.html).

Most of the time, you'll need either `text`, `int`, `bigint`, `numeric`, or `boolean`. If you're in doubt, do some research or ask your peers.

Remember to **always** have the primary key `id` as a first column. Its type will always be `SERIAL`.

```
# COLUMNS:

id: SERIAL
name: text
genre: text
```

## 4. Write the SQL

```sql
-- EXAMPLE
-- file: albums_table.sql

-- Replace the table name, column names and types.

CREATE TABLE artists (
  id SERIAL PRIMARY KEY,
  name text,
  genre text
);
```

## 5. Create the table

```bash
psql -h 127.0.0.1 database_name < music_web_app.sql
```


# Plain Route Design Recipe

_Copy this design recipe template to test-drive a plain-text Flask route._

## 1. Design the Route Signature

_Include the HTTP method, the path, and any query or body parameters._

```

# albums route
POST /albums

# With body parameters:
title=Voyage (str)
release_year=2022 (str)
artist_id=2 (int)

# Expected response (200 OK)
(No content)


GET /albums

#params
None

# Expected response (200 OK)
albums (title, release_year, artist_id), ...

```

## 2. Create Examples as Tests

_Go through each route and write down one or more example responses._

_Remember to try out different parameter values._

_Include the status code and the response body._

```python
# EXAMPLE

# POST /albums
#  Parameters:
#    title: Voyage
#    release_year: 2022
#    artist_id = 2
#  Expected response (200 OK):
"""
(No content)
"""

#GET /albums
# Parameters:
#   None
# Expected response (200 OK):
"""
album(title, release_year, artist_id)
album(title, release_year, artist_id)
"""

# POST /albums
#  Parameters: none
#  Expected response (400 Bad Request):
"""
Please provide a title, release_year, artist_id
"""
```

## 3. Test-drive the Route

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
"""
POST /albums
  Parameters:
    title: Voyage
    release_year: 2022
    artist_id: 2
  Expected response (200 OK):
  ""
"""
def test_post_albums(web_client):
    response = web_client.post('/albums', data={'title': 'Voyage', 'release_year': '2022', 'artist_id': '2'})
    assert response.status_code == 200
    assert response.data.decode('utf-8') == ''


"""
GET /albums
  Expected response (200 OK):
  "This is my home page!"
"""
def test_get_home(web_client):
    response = web_client.get('/home')
    assert response.status_code == 200
    assert response.data.decode('utf-8') == 'This is my home page!'


```

