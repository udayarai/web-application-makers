# Tests for your routes go here

# === Example Code Below ===

"""
GET /emoji
"""
def test_get_emoji(web_client):
    response = web_client.get("/emoji")
    assert response.status_code == 200
    assert response.data.decode("utf-8") == ":)"

# === End Example Code ===

"""
When: I make a GET request to /
Then: I should get a 200 response
"""
def test_get_wave(web_client):  #web_client is a pytest fixture that acts like a request
    #simulate a get request this returns a response obj
    response = web_client.get('/wave?name=Dana')

    #assert status code was 200
    assert response.status_code == 200

    #.data.decode converts binary obj to string
    assert response.data.decode('utf-8') == 'I am waving at Dana'


"""
When i send a request POST/submit
with args name = "Dana" and message = "Hello"
I excpect status code to be 200 ok 
and response to be "Thanks Dana, you sent this message: "Hello"
"""
def test_post_submit_with_arguments(web_client):
    response = web_client.post('/submit', data = {
        'name' : 'Dana',
        'message' : 'Hello'
    })

    assert response.status_code == 200
    assert response.data.decode('utf-8') == 'Thanks Dana, you sent this message: "Hello"'


#Excercise 1 - test routes

"""
When: I make a POST request to /count_vowels
And: I send "eee" as the body parameter text
Then: I should get a 200 response with 3 in the message
"""
def test_post_count_vowels_eee(web_client):
    response = web_client.post('/count_vowels', data={'text': 'eee'})
    assert response.status_code == 200
    assert response.data.decode('utf-8') == 'There are 3 vowels in "eee"'

"""
When: I make a POST request to /count_vowels
And: I send "eunoia" as the body parameter text
Then: I should get a 200 response with 5 in the message
"""
def test_post_count_vowels_eunoia(web_client):
    response = web_client.post('/count_vowels', data={'text': 'eunoia'})
    assert response.status_code == 200
    assert response.data.decode('utf-8') == 'There are 5 vowels in "eunoia"'

"""
When: I make a POST request to /count_vowels
And: I send "mercurial" as the body parameter text
Then: I should get a 200 response with 4 in the message
"""
def test_post_count_vowels_mercurial(web_client):
    response = web_client.post('/count_vowels', data={'text': 'mercurial'})
    assert response.status_code == 200
    assert response.data.decode('utf-8') == 'There are 4 vowels in "mercurial"'


"""
POST /sort-names
Parameters:
    names: Joe,Alice,Zoe,Julia,Kieran
Expected response (200 OK):
"Alice,Joe,Julia,Kieran,Zoe"
"""
def test_post_sort_names(web_client):
    response = web_client.post('/sort-names', data={'names': 'Joe,Alice,Zoe,Julia,Kieran'})
    assert response.status_code == 200
    assert response.data.decode('utf-8') == 'Alice,Joe,Julia,Kieran,Zoe'


"""
 POST /sort-names
  Parameters: none
  Expected response (400 Bad Request):

Please provide a name/s
"""
def test_post_sort_names_bad_request(web_client):
    response = web_client.post('/sort-names')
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

"""
 POST /names
  Parameters: none
  Expected response (400 Bad Request):
"No name provided to add"
"""
def test_get_add_name_without_query_parameter(web_client):
    response = web_client.get('/names')
    assert response.status_code == 400
    assert response.data.decode('utf-8') == "No name provided to add"