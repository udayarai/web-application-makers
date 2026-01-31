import os
from flask import Flask, request

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==

#say hello
@app.route('/hello', methods=['GET'])
def get_hello():
    return "Hello!"

# == Example Code Below ==

# GET /emoji
# Returns a emojiy face
# Try it:
#   ; curl http://127.0.0.1:5001/emoji
@app.route('/emoji', methods=['GET'])
def get_emoji():
    return ":)"

#Exercise 1 - create route
@app.route('/submit', methods=['POST'])
def post_submit():
    name = request.form['name']
    message = request.form['message']
    return f'Thanks {name}, you sent this message: "{message}"'

# This imports some more example routes for you to see how they work
# You can delete these lines if you don't need them.
from example_routes import apply_example_routes
apply_example_routes(app)


#Challenge1 - create route
@app.route('/wave', methods=['GET'])
def get_wave():
    name = request.args['name']
    return f"I am waving at {name}"


#Excercise1 - test route
@app.route('/count_vowels', methods=['POST'])
def post_count_vowels():
    text = request.form['text']
    vowel_count = 0
    for letter in text:
        if letter in "aeiou":
            vowel_count += 1
    
    return f'There are {vowel_count} vowels in "{text}"'


#Excercise2 - test route
@app.route('/sort-names', methods=['POST'])
def post_sort_names():
    names = request.form.get('names')       #.get returns None instead of throwing error
    print(names)
    
    if not names:
        return "Please provide a name/s", 400   #, 400 sets the status code
    
    #convert names into a list
    names_list = names.split(",")
    #sort out the list 
    names_list.sort()
    #return the sorted list as a string using join
    return ",".join(names_list)


#Challenge - test route
@app.route('/names', methods=['GET'])
def get_add_name():
    if 'add' not in request.args:
        return "No name provided to add", 400
    
    add_name = request.args['add']

    pre_defined_names= "Julia, Alice, Karim, "
    output = pre_defined_names + add_name

    return output

# == End Example Code ==

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))

