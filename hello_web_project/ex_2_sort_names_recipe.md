
# /sort-names Route Design Recipe

_Copy this design recipe template to test-drive a plain-text Flask route._

## 1. Design the Route Signature

_Include the HTTP method, the path, and any query or body parameters._

```
# Signature

# Home route
GET /

# Sorting route
POST /sort-names

# Submit sort-names route
POST /sort-names
  names: Joe,Alice,Zoe,Julia,Kieran

```

## 2. Create Examples as Tests

_Go through each route and write down one or more example responses._

_Remember to try out different parameter values._

_Include the status code and the response body._

```python

# GET /names?add=Eddie
#  Expected response (200 OK):
"""
Julia, Alice, Karim, Eddie
"""

# POST /sort-names
#  Parameters:
#    names: Joe,Alice,Zoe,Julia,Kieran
#  Expected response (200 OK):
"""
Alice,Joe,Julia,Kieran,Zoe
"""

# POST /sort-names
#  Parameters: none
#  Expected response (400 Bad Request):
"""
Please provide a name/s
"""
```

## 3. Test-drive the Route

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
"""
GET /home
  Expected response (200 OK):
  "This is my home page!"
"""
def test_get_home(web_client):
    response = web_client.get('/home')
    assert response.status_code == 200
    assert response.data.decode('utf-8') == 'This is my home page!'

"""
POST /sort-names
  Parameters:
    names: Joe,Alice,Zoe,Julia,Kieran
  Expected response (200 OK):
  "Alice,Joe,Julia,Kieran,Zoe"
"""
def test_post_sort_names(web_client):
    response = web_client.post('/submit', data={'names': 'Alice,Joe,Julia,Kieran,Zoe'})
    assert response.status_code == 200
    assert response.data.decode('utf-8') == 'Alice,Joe,Julia,Kieran,Zoe'

"""
 POST /sort-names
  Parameters: none
  Expected response (400 Bad Request):

Please provide a name/s
"""
def test_post_sort_names_bad_request(web_client):
    response = web_client.post('/submit')
    assert response.status_code == 400
    assert response.data.decode('utf-8') == 'Please provide a name/s'



"""
GET /names?add=Eddie
Query parameters:
    add=Eddie
Expected response (200 OK):
"Julia, Alice, Karim, Eddie"
"""
def test_get_add_name(web_client):
    response = web_client.get('/names?add=Eddie')
    assert response.status_code == 200
    assert response.data.decode('utf-8') == "Julia, Alice, Karim, Eddie"
```



